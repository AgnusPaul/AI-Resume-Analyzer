"""
Thin wrapper around the Anthropic API. Prompt text lives in prompts.py,
JSON parsing lives in helpers.py — this file only knows how to make the
call and hand back a result.
"""
import anthropic
import streamlit as st

from utils.helpers import parse_json_response
from utils.prompts import (
    ANALYZE_SYSTEM_PROMPT, build_analyze_prompt,
    INTERVIEW_SYSTEM_PROMPT, build_interview_prompt,
    ROADMAP_SYSTEM_PROMPT, build_roadmap_prompt,
    COVER_LETTER_SYSTEM_PROMPT, build_cover_letter_prompt,
    BULLET_REWRITE_SYSTEM_PROMPT, build_bullet_rewrite_prompt,
    SALARY_SYSTEM_PROMPT, build_salary_prompt,
)

MODEL = "claude-opus-4-6"
client = anthropic.Anthropic()


def call_claude(system_prompt: str, user_prompt: str, max_tokens: int = 2000) -> str:
    """Generic Claude API caller with error handling."""
    try:
        message = client.messages.create(
            model=MODEL,
            max_tokens=max_tokens,
            messages=[{"role": "user", "content": user_prompt}],
            system=system_prompt
        )
        return message.content[0].text
    except Exception as e:
        st.error(f"AI service error: {str(e)}")
        return ""


def analyze_resume_and_job(resume_text: str, job_text: str) -> dict:
    """Master analysis — runs deep AI analysis across 8 dimensions."""
    prompt = build_analyze_prompt(resume_text, job_text)
    response = call_claude(ANALYZE_SYSTEM_PROMPT, prompt, max_tokens=3000)
    return parse_json_response(response)


def generate_interview_questions(resume_text: str, job_text: str, difficulty: str = "medium") -> dict:
    """Generate personalized interview questions based on resume + JD."""
    prompt = build_interview_prompt(resume_text, job_text, difficulty)
    response = call_claude(INTERVIEW_SYSTEM_PROMPT, prompt, max_tokens=2500)
    return parse_json_response(response)


def generate_career_roadmap(resume_text: str, job_text: str, timeline: str = "6 months") -> dict:
    """Generate a personalised skill-building roadmap."""
    prompt = build_roadmap_prompt(resume_text, job_text, timeline)
    response = call_claude(ROADMAP_SYSTEM_PROMPT, prompt, max_tokens=2500)
    return parse_json_response(response)


def generate_cover_letter(resume_text: str, job_text: str, tone: str = "professional") -> dict:
    """Generate a tailored cover letter."""
    prompt = build_cover_letter_prompt(resume_text, job_text, tone)
    response = call_claude(COVER_LETTER_SYSTEM_PROMPT, prompt, max_tokens=1500)
    return parse_json_response(response)


def rewrite_resume_bullet(bullet: str, job_context: str) -> str:
    """Rewrite a single resume bullet for maximum impact."""
    prompt = build_bullet_rewrite_prompt(bullet, job_context)
    return call_claude(BULLET_REWRITE_SYSTEM_PROMPT, prompt, max_tokens=200)


def get_salary_insights(job_text: str, resume_text: str) -> dict:
    """Estimate salary range based on role, skills, and experience."""
    prompt = build_salary_prompt(job_text, resume_text)
    response = call_claude(SALARY_SYSTEM_PROMPT, prompt, max_tokens=800)
    return parse_json_response(response)
