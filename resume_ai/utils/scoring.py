"""
Turns raw numeric scores from the AI analysis into the labels, CSS
classes, and grades the UI renders. Kept separate from analyzer.py so
the grading scale can change (or get unit tested) without touching
page layout code.
"""

# (floor score, css stamp class, word label)
_BANDS = [
    (80, "stamp-a", "Strong"),
    (60, "stamp-b", "Solid"),
    (40, "stamp-c", "Fair"),
    (0,  "stamp-d", "Weak"),
]

_VERDICT_CALLOUT = {
    "excellent": "callout-good",
    "good": "callout-info",
    "fair": "callout-warn",
    "low": "callout-bad",
}


def score_class(score: int) -> str:
    for floor, css_class, _ in _BANDS:
        if score >= floor:
            return css_class
    return "stamp-d"


def score_word(score: int) -> str:
    for floor, _, word in _BANDS:
        if score >= floor:
            return word
    return "Weak"


def callout_class(level: str) -> str:
    return _VERDICT_CALLOUT.get((level or "").lower(), "callout-bad")


def overall_grade(result: dict) -> int:
    """Weighted average across the four headline scores, used for quick sorting in History."""
    weights = {
        "match_score": 0.4,
        "ats_score": 0.25,
        "readability_score": 0.15,
        "impact_score": 0.2,
    }
    total = sum(result.get(k, 0) * w for k, w in weights.items())
    return round(total)
