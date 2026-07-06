"""
Every prompt the app sends to Claude lives here — nothing else. Keeping
prompts out of ai_engine.py means they can be tuned, versioned, or A/B
tested without touching request/response plumbing.
"""

# ── Résumé × Job analysis ────────────────────────────────────────────────────
ANALYZE_SYSTEM_PROMPT = """You are an expert ATS system, career coach, and technical recruiter with 15 years of experience.
You analyze resumes against job descriptions with extreme precision.
Always respond with valid JSON only — no markdown, no preamble, no extra text."""


def build_analyze_prompt(resume_text: str, job_text: str) -> str:
    return f"""Analyze this resume against the job description deeply. Return a single JSON object with this exact structure:

{{
  "match_score": <integer 0-100>,
  "ats_score": <integer 0-100>,
  "readability_score": <integer 0-100>,
  "impact_score": <integer 0-100>,
  "candidate_name": "<extracted name or 'Not found'>",
  "candidate_email": "<extracted email or 'Not found'>",
  "candidate_phone": "<extracted phone or 'Not found'>",
  "years_experience": <integer or 0>,
  "current_role": "<current/most recent role or 'Not found'>",
  "education": "<highest degree and field>",

  "matched_skills": ["skill1", "skill2"],
  "missing_skills": ["skill1", "skill2"],
  "bonus_skills": ["skill1", "skill2"],

  "strengths": ["strength1", "strength2", "strength3"],
  "weaknesses": ["weakness1", "weakness2"],

  "keyword_analysis": {{
    "found_keywords": ["kw1", "kw2"],
    "missing_keywords": ["kw1", "kw2"],
    "keyword_density_score": <integer 0-100>
  }},

  "section_scores": {{
    "summary": <integer 0-100>,
    "experience": <integer 0-100>,
    "skills": <integer 0-100>,
    "education": <integer 0-100>,
    "formatting": <integer 0-100>
  }},

  "bullet_improvements": [
    {{"original": "<original bullet>", "improved": "<AI-rewritten power bullet>", "reason": "<why this is better>"}}
  ],

  "top_recommendations": [
    {{"priority": "high/medium/low", "action": "<specific action>", "impact": "<expected impact>"}}
  ],

  "job_fit_verdict": "<1 sentence honest verdict>",
  "suitability_level": "excellent/good/fair/low",
  "interview_probability": <integer 0-100>,

  "role_title": "<extracted job title>",
  "company_name": "<extracted company name or 'Not specified'>",
  "job_type": "<full-time/part-time/contract/internship>",
  "required_experience": "<e.g. 3-5 years or entry level>"
}}

RESUME:
{resume_text}

JOB DESCRIPTION:
{job_text}"""


# ── Interview questions ──────────────────────────────────────────────────────
INTERVIEW_SYSTEM_PROMPT = """You are a senior technical interviewer and HR specialist.
Generate highly targeted, personalized interview questions based on the actual content of the resume and job description.
Respond with valid JSON only."""


def build_interview_prompt(resume_text: str, job_text: str, difficulty: str) -> str:
    return f"""Generate interview questions for this candidate applying to this role.
Difficulty: {difficulty}

Return JSON:
{{
  "behavioral": [
    {{"question": "...", "hint": "<what interviewer looks for>", "sample_answer_framework": "STAR/CAR/..."}}
  ],
  "technical": [
    {{"question": "...", "hint": "...", "difficulty": "easy/medium/hard"}}
  ],
  "situational": [
    {{"question": "...", "hint": "..."}}
  ],
  "resume_based": [
    {{"question": "...", "context": "<which resume part this probes>", "hint": "..."}}
  ],
  "culture_fit": [
    {{"question": "...", "hint": "..."}}
  ],
  "tricky": [
    {{"question": "...", "why_tricky": "...", "ideal_approach": "..."}}
  ]
}}

RESUME:
{resume_text[:2000]}

JOB DESCRIPTION:
{job_text[:2000]}"""


# ── Career roadmap ───────────────────────────────────────────────────────────
ROADMAP_SYSTEM_PROMPT = """You are a career development expert and learning path designer.
Create actionable, specific roadmaps based on the actual skill gap between the resume and job.
Respond with valid JSON only."""


def build_roadmap_prompt(resume_text: str, job_text: str, timeline: str) -> str:
    return f"""Create a detailed career development roadmap to bridge the gap between this resume and job description.
Timeline: {timeline}

Return JSON:
{{
  "gap_summary": "<2 sentence summary of main skill gaps>",
  "phases": [
    {{
      "phase": 1,
      "title": "<phase name>",
      "duration": "<e.g. weeks 1-4>",
      "focus": "<main focus area>",
      "tasks": [
        {{"task": "...", "resource": "<specific course/book/tool>", "hours_per_week": <number>, "priority": "high/medium/low"}}
      ],
      "milestone": "<what you should achieve by end of phase>"
    }}
  ],
  "quick_wins": ["<action you can take this week>"],
  "certifications": [
    {{"name": "...", "provider": "...", "relevance": "...", "duration": "...", "cost": "free/paid"}}
  ],
  "projects_to_build": [
    {{"name": "...", "description": "...", "skills_demonstrated": ["..."], "difficulty": "easy/medium/hard"}}
  ],
  "networking_tips": ["..."],
  "expected_outcome": "<where you should be after {timeline}>"
}}

RESUME:
{resume_text[:2000]}

JOB:
{job_text[:1500]}"""


# ── Cover letter ──────────────────────────────────────────────────────────────
COVER_LETTER_SYSTEM_PROMPT = """You are an expert cover letter writer who crafts compelling, personalized cover letters.
Each letter must feel genuinely written for this specific person and role — never generic.
Respond with valid JSON only."""


def build_cover_letter_prompt(resume_text: str, job_text: str, tone: str) -> str:
    return f"""Write a tailored cover letter for this candidate applying to this job.
Tone: {tone}

Return JSON:
{{
  "subject_line": "<email subject>",
  "cover_letter": "<full cover letter text with paragraphs separated by \\n\\n>",
  "key_selling_points": ["<point used in letter>"],
  "personalization_notes": "<what specific things you tailored>",
  "word_count": <integer>
}}

RESUME:
{resume_text[:2000]}

JOB:
{job_text[:1500]}"""


# ── Bullet rewriting ──────────────────────────────────────────────────────────
BULLET_REWRITE_SYSTEM_PROMPT = "You are an expert resume writer. Rewrite resume bullets to be powerful, quantified, and ATS-optimized. Return only the rewritten bullet, nothing else."


def build_bullet_rewrite_prompt(bullet: str, job_context: str) -> str:
    return f"""Rewrite this resume bullet to be more impactful for this job context.
Use strong action verbs, add quantification where possible, and include relevant keywords.

Bullet: {bullet}
Job Context: {job_context[:500]}

Return only the improved bullet text."""


# ── Salary insights ───────────────────────────────────────────────────────────
SALARY_SYSTEM_PROMPT = "You are a compensation analyst with deep knowledge of tech industry salaries. Respond with valid JSON only."


def build_salary_prompt(job_text: str, resume_text: str) -> str:
    return f"""Based on this job description and candidate profile, provide salary insights.

Return JSON:
{{
  "estimated_range_usd": {{"min": <int>, "max": <int>, "median": <int>}},
  "estimated_range_inr": {{"min": <int>, "max": <int>, "median": <int>}},
  "factors_affecting_pay": ["..."],
  "negotiation_tips": ["..."],
  "market_demand": "high/medium/low",
  "role_growth_outlook": "<1 sentence>"
}}

JOB: {job_text[:1000]}
RESUME SUMMARY: {resume_text[:500]}"""
