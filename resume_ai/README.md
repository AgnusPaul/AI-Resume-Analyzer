# ResumeIQ — AI-Powered Resume Analysis and Career Assistant

A Streamlit application that uses the Claude API (Anthropic) to compare a resume against a job description and generate several career-related outputs from that comparison.

---

## What This Project Actually Does

The core of the project is **prompt engineering** — structured prompts sent to Claude that ask it to return JSON responses covering different aspects of resume-JD comparison. The app then parses that JSON and presents it in a Streamlit UI.

There is no custom ML model, no training, and no traditional NLP pipeline. All analysis is done by the LLM.

---

## Features

### 1. Resume vs Job Description Analysis
Upload a resume (PDF or DOCX) and paste a job description. The app sends both to Claude and asks it to evaluate:
- How well the resume matches the role (score out of 100)
- Skills present in the resume that match the JD
- Skills mentioned in the JD that are missing from the resume
- Additional skills on the resume not required by the JD
- Keywords found and missing from an ATS perspective
- Scores for individual resume sections (summary, experience, skills, education, formatting)
- A short overall assessment and a suggested suitability level

> Note: Scores like "ATS Score" or "Interview Probability" are LLM estimates based on the text content — they are not calculated by a real ATS system or a trained classifier. Treat them as rough guidance, not precise measurements.

### 2. Bullet Point Rewriter
Paste any resume bullet. The app sends it to Claude with the job context and returns a suggested rewrite using stronger action verbs and more specific framing.

### 3. Interview Question Generator
Based on the resume and JD text, Claude generates a set of interview questions across categories: behavioral, technical, situational, resume-specific, culture fit, and tricky questions. Questions vary by difficulty setting.

### 4. Career Roadmap Generator
Given the skill gap between resume and JD, Claude suggests a phase-wise learning plan with resources, certifications, and project ideas. Timeline is adjustable (1, 3, 6, or 12 months).

### 5. Cover Letter Generator
Claude writes a cover letter tailored to the resume content and the job description. Tone is adjustable. Output can be edited in-app and exported as TXT or DOCX.

### 6. Salary Estimate
Claude provides a rough salary range estimate (USD and INR) based on the role and candidate profile. This is an LLM estimate — not connected to any live salary database.

---

## Tech Stack

| Component | Technology |
|---|---|
| UI | Streamlit |
| LLM | Claude claude-opus-4-6 via Anthropic API |
| PDF extraction | PyMuPDF |
| DOCX extraction | python-docx |
| Language | Python 3.9+ |

---

## Project Structure

```
resume_ai/
├── app.py                      # Entry point: page config, nav, CSS loader
├── pages/                      # One file per screen
│   ├── home.py                 # Landing page
│   ├── analyzer.py             # Main analysis UI and results display
│   ├── interview_prep.py       # Interview question generator
│   ├── career_roadmap.py       # Roadmap generator
│   ├── cover_letter.py         # Cover letter generator
│   ├── history.py              # Browse/reopen saved case files
│   └── settings.py             # Session controls, app info
├── utils/                      # AI + logic, split by responsibility
│   ├── ai_engine.py            # Claude API call plumbing only
│   ├── prompts.py              # All system/user prompt templates
│   ├── validators.py           # Input validation (resume/JD/file type)
│   ├── scoring.py              # Score → grade/label/CSS-class mapping
│   ├── helpers.py              # JSON parsing, text truncation, misc
│   ├── storage.py              # Local persistence for saved reports
│   └── extractor.py            # File parsing (PDF/DOCX) and PDF export
├── assets/                     # Branding and static assets
│   ├── logo.png
│   ├── styles.css              # Full design system (loaded by app.py)
│   ├── icons/                  # Small themed SVG icons
│   └── screenshots/            # Screenshots used in this README
├── storage/                    # Local, file-based persistence
│   ├── reports/                # Saved analysis JSON files
│   ├── uploaded_resumes/       # (reserved for future use)
│   └── temp/                   # (reserved for future use)
├── sample_data/                # Try the app instantly without your own files
│   ├── sample_resume.pdf
│   ├── sample_resume.txt
│   └── sample_jd.txt
├── .streamlit/
│   └── config.toml             # Theme config
├── requirements.txt
└── README.md
```

`storage/` is plain JSON-on-disk — enough for a single-user local run. If this
ever needs to support multiple users or a real deployment, that's the natural
place to swap in SQLite/Postgres without touching any page code (`history.py`
and `analyzer.py` only call functions in `utils/storage.py`).

---

## Screenshots

| Front Desk | Analyzer |
|---|---|
| ![Home](assets/screenshots/home.png) | ![Analyzer](assets/screenshots/analyzer.png) |



## Setup

### Requirements
- Python 3.9+
- Anthropic API key — get one at [console.anthropic.com](https://console.anthropic.com)

### Installation

```bash
git clone https://github.com/yourusername/resumeiq.git
cd resumeiq

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### API Key

```bash
# macOS/Linux
export ANTHROPIC_API_KEY=your_key_here

# Windows
set ANTHROPIC_API_KEY=your_key_here
```

Or use Streamlit secrets — create `.streamlit/secrets.toml`:
```toml
ANTHROPIC_API_KEY = "your_key_here"
```
Then change the client initialization near the top of `utils/ai_engine.py` to:
```python
client = anthropic.Anthropic(api_key=st.secrets["ANTHROPIC_API_KEY"])
```

### Run

```bash
streamlit run app.py
```

---

## How to Use

1. Open the app at `http://localhost:8501`
2. Go to **Analyzer**
3. Click **Load a Sample Case** to try it instantly, or upload your own resume (PDF/DOCX) and paste a job description
4. Click **Open the Case** — takes 15–20 seconds
5. Browse the results
6. Use the other pages (Interview Prep, Roadmap, Cover Letter) for additional outputs
7. Export results as JSON, PDF, or TXT
8. Revisit past runs anytime from **History**

---

## Limitations to Be Aware Of

- **All scores are LLM-generated estimates.** There is no ground truth validation. Claude's assessment of "ATS compatibility" or "interview probability" reflects what the model infers from the text — not a real recruiter or ATS system.
- **Salary estimates** are based on the LLM's training data and are rough approximations. They are not sourced from a live salary API.
- **Quality depends on input quality.** A poorly formatted resume or vague job description will produce less useful output.
- **Locally persisted, not cloud-synced.** Completed analyses are saved as JSON files under `storage/reports/` so they survive a page refresh (see the History page) — but this is plain local disk, not a database, and won't sync across machines or deployments.

---

## Possible Extensions

- Fetch job description directly from a LinkedIn or Naukri URL
- Compare multiple resume versions against the same JD
- Replace `storage/` with SQLite or Postgres for multi-user/cloud deployment
- Add a resume builder that generates a draft from scratch
- Integrate a real salary API (e.g. Levels.fyi, Glassdoor) for more accurate estimates

---

## Built With

- [Anthropic Claude](https://anthropic.com)
- [Streamlit](https://streamlit.io)
- [PyMuPDF](https://pymupdf.readthedocs.io)
- [python-docx](https://python-docx.readthedocs.io)

---

*Built as an internship project.*
