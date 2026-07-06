"""
Generic, dependency-light helper functions used across the app.
Nothing in here should know about Streamlit, prompts, or scoring rules —
keep it small and reusable.
"""
import json
import re


def parse_json_response(text: str) -> dict:
    """Safely parse JSON out of a raw LLM response, stripping markdown fences."""
    if not text:
        return {}
    try:
        clean = re.sub(r"```(?:json)?", "", text).strip().rstrip("```").strip()
        return json.loads(clean)
    except Exception:
        return {}


def truncate(text: str, max_chars: int) -> str:
    """Trim text to a max character length, used to keep prompts within budget."""
    if not text:
        return ""
    return text[:max_chars]


def safe_get(data: dict, key: str, default=None):
    """dict.get that also treats None values as missing."""
    value = data.get(key, default)
    return value if value is not None else default


def word_count(text: str) -> int:
    if not text:
        return 0
    return len(text.split())


def timestamp_slug() -> str:
    """Filesystem-safe timestamp, e.g. 2026-07-06_143210, for naming saved files."""
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d_%H%M%S")
