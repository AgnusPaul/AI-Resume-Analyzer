import streamlit as st
from utils.ai_engine import MODEL
from utils.storage import list_reports

def show_settings():
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="eyebrow">Back Office</div>
    <h1 style="font-size:1.9rem; font-weight:700; margin-bottom:0.3rem;">Settings</h1>
    <p style="color: #6b6355; margin-bottom: 2rem; max-width:640px;">Session controls and information about how the desk is configured.</p>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-head">Desk Configuration<span class="tag-no">Read-only</span></div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("AI Model", MODEL)
    with col2:
        st.metric("Cases on File", len(list_reports()))
    with col3:
        has_resume = "Yes" if st.session_state.get("resume_text") else "No"
        st.metric("Active Résumé Loaded", has_resume)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-head">Session<span class="tag-no">This browser tab only</span></div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="callout callout-warn" style="margin-bottom:1rem;">
        <div class="callout-title">Clearing session data</div>
        <div class="callout-body">This clears the résumé, job posting, and any results currently loaded in this tab.
        Saved case files in History are not affected — delete those individually from the History page.</div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Clear Current Session", type="secondary"):
        for key in ["resume_text", "job_text", "analysis_result", "interview_questions", "roadmap", "cover_letter"]:
            if key in st.session_state:
                st.session_state[key] = "" if key in ("resume_text", "job_text") else None
        st.success("Session cleared.")
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-head">About<span class="tag-no">Case File AI-001</span></div>', unsafe_allow_html=True)
    st.markdown("""
    <div style="font-size:0.88rem; color:#6b6355; line-height:1.7;">
        ResumeIQ scores résumés against job postings across eight dimensions, then generates rewrites,
        interview questions, a learning roadmap, and a cover letter from the same two documents.
        Nothing is sent anywhere except the Anthropic API used to run the analysis; saved reports
        live locally in <code>storage/reports</code>.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
