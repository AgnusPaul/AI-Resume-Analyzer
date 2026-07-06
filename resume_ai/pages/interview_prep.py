import streamlit as st
from utils.ai_engine import generate_interview_questions

def show_interview_prep():
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="eyebrow">Desk Tool 02</div>
    <h1 style="font-size:1.9rem; font-weight:700; margin-bottom:0.3rem;">Interview Prep</h1>
    <p style="color: #6b6355; margin-bottom: 2rem; max-width:640px;">Questions pulled from your actual résumé and this actual posting — not a generic bank pulled off a shelf.</p>
    """, unsafe_allow_html=True)

    if not st.session_state.resume_text or not st.session_state.job_text:
        st.markdown("""
        <div class="callout callout-warn">
            <div class="callout-title">File incomplete</div>
            <div class="callout-body">No résumé or job posting on record. Visit the Analyzer first and submit both.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Go to Analyzer"):
            st.session_state.page = "analyzer"
            st.rerun()
        return

    col1, col2 = st.columns([2, 1])
    with col1:
        difficulty = st.select_slider("Question Difficulty", options=["easy", "medium", "hard"], value="medium")
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        generate = st.button("Generate Questions", use_container_width=True)

    if generate:
        with st.spinner("Drafting questions from the case file..."):
            questions = generate_interview_questions(
                st.session_state.resume_text,
                st.session_state.job_text,
                difficulty
            )
        if questions:
            st.session_state.interview_questions = questions
            st.success("Question set ready.")

    questions = st.session_state.get("interview_questions", {})

    if questions:
        st.markdown("<br>", unsafe_allow_html=True)
        tabs = st.tabs(["Behavioral", "Technical", "Situational", "Resume-Based", "Culture Fit", "Tricky"])

        question_categories = [
            ("behavioral", tabs[0]),
            ("technical", tabs[1]),
            ("situational", tabs[2]),
            ("resume_based", tabs[3]),
            ("culture_fit", tabs[4]),
            ("tricky", tabs[5])
        ]

        for key, tab in question_categories:
            with tab:
                items = questions.get(key, [])
                if not items:
                    st.markdown('<p style="color:#8f8874;">No questions filed in this category.</p>', unsafe_allow_html=True)
                    continue
                for i, q in enumerate(items):
                    question_text = q.get("question", "")
                    hint = q.get("hint", "")
                    with st.expander(f"Q{i+1}: {question_text}"):
                        st.markdown(f'<div style="font-size:1rem; color:#232a1f; margin-bottom:0.75rem; font-weight:500; font-family:\'Fraunces\',serif;">{question_text}</div>', unsafe_allow_html=True)

                        # Extra fields by type
                        if key == "behavioral":
                            framework = q.get("sample_answer_framework", "")
                            if framework:
                                st.markdown(f'<span class="tag tag-bonus">Framework: {framework}</span>', unsafe_allow_html=True)
                        elif key == "technical":
                            diff = q.get("difficulty", "")
                            if diff:
                                st.markdown(f'<span class="field-label">Difficulty: {diff}</span>', unsafe_allow_html=True)
                        elif key == "resume_based":
                            context = q.get("context", "")
                            if context:
                                st.markdown(f'<div class="callout callout-info" style="margin-bottom:0.6rem;"><span class="callout-body">Probes: {context}</span></div>', unsafe_allow_html=True)
                        elif key == "tricky":
                            why = q.get("why_tricky", "")
                            approach = q.get("ideal_approach", "")
                            if why:
                                st.markdown(f'<div class="callout callout-bad" style="margin-bottom:0.5rem;"><div class="callout-title">Why it\'s tricky</div><span class="callout-body">{why}</span></div>', unsafe_allow_html=True)
                            if approach:
                                st.markdown(f'<div class="callout callout-good"><div class="callout-title">Ideal approach</div><span class="callout-body">{approach}</span></div>', unsafe_allow_html=True)

                        if hint:
                            st.markdown(f'<div style="background:#f2ecdb; border-radius:2px; padding:0.6rem 0.75rem; font-size:0.82rem; color:#6b6355; margin-top:0.6rem;">What the interviewer is listening for: {hint}</div>', unsafe_allow_html=True)

                        # Practice area
                        st.text_area(f"Your practice answer", key=f"answer_{key}_{i}", placeholder="Type your practice answer here...", height=100)

        # Export questions
        st.markdown('<hr class="stitch">', unsafe_allow_html=True)
        import json
        json_str = json.dumps(questions, indent=2)
        st.download_button("Download All Questions", json_str, "interview_questions.json", "application/json")

    st.markdown('</div>', unsafe_allow_html=True)
