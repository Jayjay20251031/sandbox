from app.classifier import HSClassifier


def test_top_match_for_smartphone():
    classifier = HSClassifier()
    matches = classifier.top_matches("Latest smartphone with 5G mobile wireless capability and touchscreen display", limit=3)
    assert matches
    assert matches[0].code == "8517.62.00.00"
    assert "mobile" in matches[0].matched_keywords


def test_match_requires_keywords():
    classifier = HSClassifier()
    matches = classifier.top_matches("Office workstation desk made from solid wood", limit=3)
    assert matches
    assert matches[0].code == "9403.60.90.11"
