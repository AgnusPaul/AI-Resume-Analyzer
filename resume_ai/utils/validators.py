"""
Validation rules for user input, kept separate from page/UI logic so
they can be unit tested and reused (e.g. by an API layer later).
"""
from __future__ import annotations

MIN_RESUME_WORDS = 30
MIN_JOB_WORDS = 15
ALLOWED_RESUME_EXTENSIONS = {"pdf", "docx", "txt"}


def validate_resume_text(text: str) -> tuple[bool, str]:
    """Returns (is_valid, message)."""
    if not text or not text.strip():
        return False, "The file is incomplete — add a résumé first."
    if len(text.split()) < MIN_RESUME_WORDS:
        return False, f"That résumé looks too short to review (under {MIN_RESUME_WORDS} words). Add more detail."
    return True, ""


def validate_job_text(text: str) -> tuple[bool, str]:
    if not text or not text.strip():
        return False, "The file is incomplete — attach a job posting."
    if len(text.split()) < MIN_JOB_WORDS:
        return False, f"That job posting looks too short (under {MIN_JOB_WORDS} words). Paste the full description."
    return True, ""


def validate_file_extension(filename: str) -> tuple[bool, str]:
    if not filename or "." not in filename:
        return False, "Couldn't determine the file type."
    ext = filename.rsplit(".", 1)[-1].lower()
    if ext not in ALLOWED_RESUME_EXTENSIONS:
        return False, f"Unsupported file type '.{ext}'. Use PDF, DOCX, or TXT."
    return True, ""
