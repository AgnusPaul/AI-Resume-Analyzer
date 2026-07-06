import streamlit as st
import os

st.set_page_config(
    page_title="ResumeIQ — Case File",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from pages.home import show_home
from pages.analyzer import show_analyzer
from pages.interview_prep import show_interview_prep
from pages.career_roadmap import show_career_roadmap
from pages.cover_letter import show_cover_letter
from pages.history import show_history
from pages.settings import show_settings

# ── Design system: The Reviewer's Desk ───────────────────────────────────────
# A case file / editorial dossier aesthetic — your resume, annotated and
# stamped by a meticulous reviewer. Parchment paper, ink navy, brick-red
# pen marks, rubber-stamp verdicts, manila folder-tab navigation.
# Full stylesheet lives in assets/styles.css for maintainability.
def load_css(path: str) -> str:
    with open(path, "r") as f:
        return f.read()

_ASSETS_DIR = os.path.join(os.path.dirname(__file__), "assets")
st.markdown(f"<style>{load_css(os.path.join(_ASSETS_DIR, 'styles.css'))}</style>", unsafe_allow_html=True)


# ── Session State Init ───────────────────────────────────────────────────────
if "page" not in st.session_state:
    st.session_state.page = "home"
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""
if "job_text" not in st.session_state:
    st.session_state.job_text = ""

# ── Masthead ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="masthead">
    <div class="masthead-mark">Résumé IQ<span class="dot">.</span></div>
    <div class="masthead-sub">Case File No. AI&#8209;001 &nbsp;·&nbsp; Career Intelligence Desk</div>
</div>
""", unsafe_allow_html=True)

# ── Folder-tab navigation ────────────────────────────────────────────────────
pages = {
    "home": "Front Desk",
    "analyzer": "Analyzer",
    "interview_prep": "Interview Prep",
    "career_roadmap": "Roadmap",
    "cover_letter": "Cover Letter",
    "history": "History",
    "settings": "Settings",
}

_active_key = st.session_state.page
st.markdown(f"""
<style>
.st-key-nav_{_active_key} button {{
    background: var(--paper-card) !important;
    color: var(--ink) !important;
    font-weight: 600 !important;
    border-color: var(--ink) !important;
    transform: translateY(0px) !important;
}}
</style>
""", unsafe_allow_html=True)

with st.container(key="foldernav"):
    cols = st.columns([1, 1, 1, 1, 1, 1, 1, 1])
    for i, (key, label) in enumerate(pages.items()):
        with cols[i]:
            if st.button(label, key=f"nav_{key}", use_container_width=True):
                st.session_state.page = key
                st.rerun()
st.markdown('<div class="nav-shelf"></div>', unsafe_allow_html=True)

# ── Route Pages ──────────────────────────────────────────────────────────────
page = st.session_state.page

if page == "home":
    show_home()
elif page == "analyzer":
    show_analyzer()
elif page == "interview_prep":
    show_interview_prep()
elif page == "career_roadmap":
    show_career_roadmap()
elif page == "cover_letter":
    show_cover_letter()
elif page == "history":
    show_history()
elif page == "settings":
    show_settings()
