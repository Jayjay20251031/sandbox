"""Utilities for suggesting Canadian HS codes based on product descriptions."""
from __future__ import annotations

import json
import math
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Iterable, List, Sequence

DATA_PATH = Path(__file__).resolve().parent / "data" / "hs_reference.json"


@dataclass
class HSMatch:
    """Represents a scored HS code suggestion."""

    code: str
    title: str
    description: str
    notes: str
    duty_rate: float
    score: float
    matched_keywords: List[str]

    def confidence(self) -> float:
        """Normalize the score to a confidence percentage."""
        # Using sigmoid to squash into 0-1 range for a smoother curve.
        return 1 / (1 + math.exp(-self.score))


class HSClassifier:
    """Simple keyword-based classifier for HS code suggestions."""

    def __init__(self, records: Sequence[dict[str, object]] | None = None) -> None:
        self._records = list(records or self._load_records())

    @staticmethod
    @lru_cache(maxsize=1)
    def _load_records() -> tuple[dict[str, object], ...]:
        with DATA_PATH.open("r", encoding="utf-8") as fp:
            data = json.load(fp)
        return tuple(data)

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        return [token.strip(".,;:!?").lower() for token in text.split() if token]

    def score_description(self, description: str) -> List[HSMatch]:
        """Return scored HS code matches for the provided description."""
        tokens = set(self._tokenize(description))
        matches: list[HSMatch] = []
        for record in self._records:
            keywords: Iterable[str] = record.get("keywords", [])  # type: ignore[assignment]
            matched = sorted(token for token in keywords if token in tokens)
            if not matched:
                # Fall back to substring heuristics when tokens do not align exactly.
                matched = sorted(
                    keyword
                    for keyword in keywords
                    if keyword in description.lower()
                )
            # Base score on keyword overlap length and coverage ratio.
            overlap = len(matched)
            if overlap == 0:
                continue
            coverage = overlap / max(len(keywords), 1)
            score = overlap + coverage
            matches.append(
                HSMatch(
                    code=str(record["code"]),
                    title=str(record["title"]),
                    description=str(record["description"]),
                    notes=str(record["notes"]),
                    duty_rate=float(record.get("duty_rate", 0.0)),
                    score=score,
                    matched_keywords=matched,
                )
            )
        matches.sort(key=lambda match: match.score, reverse=True)
        return matches

    def top_matches(self, description: str, limit: int = 5) -> List[HSMatch]:
        """Return the top `limit` matches for a description."""
        return self.score_description(description)[:limit]


__all__ = ["HSClassifier", "HSMatch"]
