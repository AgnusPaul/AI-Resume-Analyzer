"""
Local filesystem persistence for analysis reports.

This is intentionally simple — JSON files on disk, no database. It's
enough to power the History page for a single-user local run. If this
app ever needs multi-user or cloud deployment, swap this module for a
SQLite or Postgres-backed version; nothing outside this file should
need to change (history.py only calls the functions below).
"""
from __future__ import annotations
import json
import os

from utils.helpers import timestamp_slug

_STORAGE_ROOT = os.path.join(os.path.dirname(os.path.dirname(__file__)), "storage")
REPORTS_DIR = os.path.join(_STORAGE_ROOT, "reports")
UPLOADS_DIR = os.path.join(_STORAGE_ROOT, "uploaded_resumes")
TEMP_DIR = os.path.join(_STORAGE_ROOT, "temp")

for _dir in (REPORTS_DIR, UPLOADS_DIR, TEMP_DIR):
    os.makedirs(_dir, exist_ok=True)


def save_report(analysis: dict) -> str | None:
    """Persist an analysis result as a JSON case file. Returns the filename, or None on failure."""
    if not analysis:
        return None
    try:
        candidate = (analysis.get("candidate_name") or "candidate").strip().replace(" ", "_")[:40]
        filename = f"{timestamp_slug()}_{candidate}.json"
        path = os.path.join(REPORTS_DIR, filename)
        with open(path, "w") as f:
            json.dump(analysis, f, indent=2)
        return filename
    except Exception:
        return None


def list_reports() -> list[dict]:
    """Return lightweight metadata for every saved report, newest first."""
    reports = []
    try:
        for filename in sorted(os.listdir(REPORTS_DIR), reverse=True):
            if not filename.endswith(".json"):
                continue
            try:
                with open(os.path.join(REPORTS_DIR, filename)) as f:
                    data = json.load(f)
                reports.append({
                    "filename": filename,
                    "candidate_name": data.get("candidate_name", "Unknown"),
                    "role_title": data.get("role_title", "Unknown role"),
                    "match_score": data.get("match_score", 0),
                    "suitability_level": data.get("suitability_level", "n/a"),
                })
            except Exception:
                continue
    except FileNotFoundError:
        pass
    return reports


def load_report(filename: str) -> dict:
    path = os.path.join(REPORTS_DIR, filename)
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return {}


def delete_report(filename: str) -> bool:
    path = os.path.join(REPORTS_DIR, filename)
    try:
        os.remove(path)
        return True
    except Exception:
        return False
