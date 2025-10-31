"""FastAPI application exposing HS code suggestions for Canadian imports."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from .classifier import HSClassifier

app = FastAPI(title="Canadian HS Code Assistant")
classifier = HSClassifier()

BASE_DIR = Path(__file__).resolve().parent

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")


class ClassificationRequest(BaseModel):
    description: str = Field(..., min_length=10, description="Product description provided by the user.")
    limit: int = Field(default=5, ge=1, le=10, description="Maximum number of suggestions to return.")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/api/classify")
async def classify(request: ClassificationRequest) -> JSONResponse:
    matches = classifier.top_matches(request.description, limit=request.limit)
    if not matches:
        raise HTTPException(status_code=404, detail="No HS code suggestions available for the provided description.")
    payload: List[Dict[str, Any]] = [
        {
            "code": match.code,
            "title": match.title,
            "description": match.description,
            "notes": match.notes,
            "duty_rate": match.duty_rate,
            "confidence": round(match.confidence() * 100, 2),
            "matched_keywords": match.matched_keywords,
        }
        for match in matches
    ]
    return JSONResponse({"results": payload})


@app.get("/api/health")
async def health() -> Dict[str, str]:
    return {"status": "ok"}


__all__ = ["app"]
