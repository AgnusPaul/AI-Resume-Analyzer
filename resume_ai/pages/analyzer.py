import streamlit as st
import time
import json
from utils.extractor import extract_text, export_analysis_to_pdf
from utils.ai_engine import analyze_resume_and_job, rewrite_resume_bullet, get_salary_insights
from utils.scoring import score_class, score_word, callout_class
from utils.validators import validate_resume_text, validate_job_text
from utils.storage import save_report

def render_score_card(label, score):
    cls = score_class(score)
    st.markdown(f"""
    <div class="stamp-wrap">
        <div class="stamp {cls}">
            <span class="stamp-num">{score}</span>
            <span class="stamp-word">{score_word(score)}</span>
        </div>
        <div class="stamp-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)
    st.progress(score / 100)

def show_analyzer():
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="eyebrow">Desk Tool 01</div>
    <h1 style="font-size:1.9rem; font-weight:700; margin-bottom:0.3rem;">The Analyzer</h1>
    <p style="color: #6b6355; margin-bottom: 1rem; max-width:640px;">Submit the résumé and the posting side by side. The desk reads both and returns a scored, annotated verdict.</p>
    """, unsafe_allow_html=True)

    col_sample, _ = st.columns([1, 3])
    with col_sample:
        if st.button("Load a Sample Case", help="Fills in a sample résumé and job posting so you can try the desk instantly"):
            import os
            sample_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "sample_data")
            try:
                with open(os.path.join(sample_dir, "sample_resume.txt")) as f:
                    st.session_state.resume_text = f.read()
                with open(os.path.join(sample_dir, "sample_jd.txt")) as f:
                    st.session_state.job_text = f.read()
                st.rerun()
            except FileNotFoundError:
                st.warning("Sample files not found on disk.")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Input Section ────────────────────────────────────────────────────────
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.markdown('<div class="field-label">Exhibit 1 — Your Résumé</div><br>', unsafe_allow_html=True)
        upload_tab, paste_tab = st.tabs(["Upload File", "Paste Text"])
        with upload_tab:
            uploaded = st.file_uploader("PDF, DOCX, or TXT", type=["pdf", "docx", "txt"], label_visibility="collapsed")
            if uploaded:
                with st.spinner("Extracting text..."):
                    text = extract_text(uploaded)
                if text:
                    st.session_state.resume_text = text
                    st.success(f"Logged {len(text.split())} words on file")
        with paste_tab:
            pasted = st.text_area("Paste your resume text here", height=200, placeholder="Copy and paste your resume content...", value=st.session_state.get("resume_text", "") if not uploaded else "")
            if pasted:
                st.session_state.resume_text = pasted

    with col2:
        st.markdown('<div class="field-label">Exhibit 2 — The Job Posting</div><br>', unsafe_allow_html=True)
        st.session_state.job_text = st.text_area(
            "Paste the job description",
            height=280,
            placeholder="Copy the full job description from LinkedIn, Naukri, Indeed, or any job board...",
            value=st.session_state.get("job_text", ""),
            label_visibility="collapsed"
        )

    # ── Analyze Button ───────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    col_a, col_b, col_c = st.columns([2, 1, 2])
    with col_b:
        analyze_clicked = st.button("Open the Case", use_container_width=True)

    if analyze_clicked:
        valid_resume, msg_resume = validate_resume_text(st.session_state.resume_text)
        if not valid_resume:
            st.error(msg_resume)
            return
        valid_job, msg_job = validate_job_text(st.session_state.job_text)
        if not valid_job:
            st.error(msg_job)
            return

        with st.spinner("The desk is reading both documents. Twenty seconds, roughly..."):
            result = analyze_resume_and_job(
                st.session_state.resume_text,
                st.session_state.job_text
            )
        if result:
            st.session_state.analysis_result = result
            save_report(result)
            st.success("Case closed — findings below.")
        else:
            st.error("The review could not be completed. Check the API key and try again.")
            return

    # ── Results ──────────────────────────────────────────────────────────────
    if st.session_state.analysis_result:
        r = st.session_state.analysis_result
        st.markdown('<hr class="stitch">', unsafe_allow_html=True)

        # Candidate + Role header
        verdict = r.get('suitability_level', 'N/A')
        st.markdown(f"""
        <div style="display: flex; gap: 1.5rem; flex-wrap: wrap; align-items: flex-start; margin-bottom: 2rem; padding-bottom:1.5rem; border-bottom:1px solid #c9bd9c;">
            <div style="flex: 1; min-width: 200px;">
                <div class="field-label">Candidate on file</div>
                <div style="font-family:'Fraunces',serif; font-size: 1.15rem; font-weight: 600; color: #232a1f; margin-top:0.2rem;">{r.get('candidate_name', 'N/A')}</div>
                <div style="font-size: 0.85rem; color: #6b6355;">{r.get('current_role', '')} · {r.get('years_experience', 0)} yrs experience</div>
            </div>
            <div style="font-family:'Fraunces',serif; font-size: 1.5rem; color: rgba(35,42,31,0.2); padding-top: 0.3rem;">&rarr;</div>
            <div style="flex: 1; min-width: 200px;">
                <div class="field-label">Target role</div>
                <div style="font-family:'Fraunces',serif; font-size: 1.15rem; font-weight: 600; color: #232a1f; margin-top:0.2rem;">{r.get('role_title', 'N/A')}</div>
                <div style="font-size: 0.85rem; color: #6b6355;">{r.get('company_name', '')} · {r.get('job_type', '')}</div>
            </div>
            <div>
                <div class="field-label">Verdict</div>
                <div class="callout {callout_class(verdict)}" style="margin-top:0.3rem; padding:0.35rem 0.75rem; display:inline-block;">
                    <span style="font-family:'IBM Plex Mono',monospace; font-weight:700; text-transform:uppercase; font-size:0.85rem;">{verdict}</span>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Score Cards ──
        st.markdown('<div class="section-head">Score Breakdown<span class="tag-no">Form 8-A</span></div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1: render_score_card("Match Score", r.get("match_score", 0))
        with c2: render_score_card("ATS Score", r.get("ats_score", 0))
        with c3: render_score_card("Readability", r.get("readability_score", 0))
        with c4: render_score_card("Impact Score", r.get("impact_score", 0))

        st.markdown("<br>", unsafe_allow_html=True)

        # Interview probability banner
        prob = r.get("interview_probability", 0)
        st.markdown(f"""
        <div class="callout {callout_class(verdict)}" style="display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem; margin-bottom: 1.75rem;">
            <div>
                <div class="callout-title">Desk assessment</div>
                <div class="callout-body">{r.get('job_fit_verdict', '')}</div>
            </div>
            <div style="text-align: right;">
                <div class="field-label">Interview odds</div>
                <div style="font-family:'Fraunces',serif; font-size: 1.9rem; font-weight: 700; color:#232a1f;">{prob}%</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── Section Scores ──
        sec = r.get("section_scores", {})
        if sec:
            st.markdown('<div class="section-head">Section-by-Section<span class="tag-no">Form 8-B</span></div>', unsafe_allow_html=True)
            cols = st.columns(len(sec))
            for i, (k, v) in enumerate(sec.items()):
                with cols[i]:
                    render_score_card(k.capitalize(), v)
            st.markdown("<br>", unsafe_allow_html=True)

        # ── Skills Analysis ──
        st.markdown('<div class="section-head">Skills on File<span class="tag-no">Form 8-C</span></div>', unsafe_allow_html=True)
        matched = r.get("matched_skills", [])
        missing = r.get("missing_skills", [])
        bonus = r.get("bonus_skills", [])

        col_s1, col_s2, col_s3 = st.columns(3)
        with col_s1:
            st.markdown(f'<div class="field-label">Matched ({len(matched)})</div>', unsafe_allow_html=True)
            tags = "".join([f'<span class="tag tag-match">{s}</span>' for s in matched])
            st.markdown(f'<div style="margin-top:0.5rem;">{tags}</div>' if tags else '<div style="color:#8f8874;font-size:0.85rem;margin-top:0.5rem;">None found</div>', unsafe_allow_html=True)
        with col_s2:
            st.markdown(f'<div class="field-label">Missing ({len(missing)})</div>', unsafe_allow_html=True)
            tags = "".join([f'<span class="tag tag-missing">{s}</span>' for s in missing])
            st.markdown(f'<div style="margin-top:0.5rem;">{tags}</div>' if tags else '<div style="color:#8f8874;font-size:0.85rem;margin-top:0.5rem;">None — clean file</div>', unsafe_allow_html=True)
        with col_s3:
            st.markdown(f'<div class="field-label">Bonus ({len(bonus)})</div>', unsafe_allow_html=True)
            tags = "".join([f'<span class="tag tag-bonus">{s}</span>' for s in bonus])
            st.markdown(f'<div style="margin-top:0.5rem;">{tags}</div>' if tags else '<div style="color:#8f8874;font-size:0.85rem;margin-top:0.5rem;">None found</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Keyword Analysis ──
        kw = r.get("keyword_analysis", {})
        if kw:
            st.markdown('<div class="section-head">ATS Keyword Check<span class="tag-no">Form 8-D</span></div>', unsafe_allow_html=True)
            col_k1, col_k2 = st.columns([1, 2])
            with col_k1:
                render_score_card("Keyword Density", kw.get("keyword_density_score", 0))
            with col_k2:
                found_kw = kw.get("found_keywords", [])
                missing_kw = kw.get("missing_keywords", [])
                st.markdown('<div class="field-label">Found in résumé</div>', unsafe_allow_html=True)
                st.markdown(" ".join([f'<span class="tag tag-match">{k}</span>' for k in found_kw[:12]]) or "—", unsafe_allow_html=True)
                st.markdown('<div class="field-label" style="margin-top:0.6rem;">Missing — add these</div>', unsafe_allow_html=True)
                st.markdown(" ".join([f'<span class="tag tag-missing">{k}</span>' for k in missing_kw[:12]]) or "—", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # ── Strengths & Weaknesses ──
        col_sw1, col_sw2 = st.columns(2)
        with col_sw1:
            st.markdown('<div class="section-head">Strengths<span class="tag-no">Notes, p.1</span></div>', unsafe_allow_html=True)
            for s in r.get("strengths", []):
                st.markdown(f"""<div style="display:flex; gap:0.5rem; align-items:flex-start; margin-bottom:0.5rem;">
                    <span style="color:#3f5d3a; font-family:'IBM Plex Mono',monospace; margin-top:1px;">+</span>
                    <span style="font-size:0.9rem; color:#232a1f;">{s}</span></div>""", unsafe_allow_html=True)
        with col_sw2:
            st.markdown('<div class="section-head">Needs Work<span class="tag-no">Notes, p.2</span></div>', unsafe_allow_html=True)
            for w in r.get("weaknesses", []):
                st.markdown(f"""<div style="display:flex; gap:0.5rem; align-items:flex-start; margin-bottom:0.5rem;">
                    <span style="color:#9c3a2e; font-family:'IBM Plex Mono',monospace; margin-top:1px;">&minus;</span>
                    <span style="font-size:0.9rem; color:#232a1f;">{w}</span></div>""", unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Bullet Improvements ──
        bullet_improvements = r.get("bullet_improvements", [])
        if bullet_improvements:
            st.markdown('<div class="section-head">Redlines<span class="tag-no">Bullet rewrites</span></div>', unsafe_allow_html=True)
            st.markdown('<p style="color:#6b6355; font-size:0.85rem; margin-bottom:1rem; margin-top:-0.5rem;">Weak bullets, struck through and reissued.</p>', unsafe_allow_html=True)
            for b in bullet_improvements[:4]:
                with st.expander(f"{b.get('original', '')[:70]}..."):
                    col_b1, col_b2 = st.columns(2)
                    with col_b1:
                        st.markdown('<div class="field-label">As filed</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="callout callout-bad" style="margin-top:0.4rem;"><span class="callout-body" style="text-decoration:line-through; text-decoration-color:rgba(156,58,46,0.4);">{b.get("original", "")}</span></div>', unsafe_allow_html=True)
                    with col_b2:
                        st.markdown('<div class="field-label">Reissued</div>', unsafe_allow_html=True)
                        st.markdown(f'<div class="callout callout-good" style="margin-top:0.4rem;"><span class="callout-body">{b.get("improved", "")}</span></div>', unsafe_allow_html=True)
                    st.markdown(f'<div style="font-size:0.8rem; color:#6b6355; margin-top:0.6rem;">Note: {b.get("reason", "")}</div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # ── Custom Bullet Rewriter ──
        st.markdown('<div class="section-head">Submit a Bullet for Review<span class="tag-no">Walk-in</span></div>', unsafe_allow_html=True)
        custom_bullet = st.text_input("Paste any resume bullet to get an AI-improved version", placeholder="e.g. Worked on backend systems for the company...", label_visibility="collapsed")
        if st.button("Rewrite This Bullet"):
            if custom_bullet:
                with st.spinner("Reissuing..."):
                    rewritten = rewrite_resume_bullet(custom_bullet, st.session_state.job_text)
                st.markdown(f'<div class="callout callout-good" style="margin-top:0.6rem;"><span class="callout-body">{rewritten}</span></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # ── Recommendations ──
        recs = r.get("top_recommendations", [])
        if recs:
            st.markdown('<div class="section-head">Action Plan<span class="tag-no">Ranked by priority</span></div>', unsafe_allow_html=True)
            for rec in recs:
                p = rec.get("priority", "medium").lower()
                st.markdown(f"""
                <div class="priority-row {p}">
                    <span class="priority-chip">{p}</span>
                    <div>
                        <div style="font-size: 0.9rem; color: #232a1f;">{rec.get('action', '')}</div>
                        <div style="font-size: 0.8rem; color: #6b6355; margin-top:0.15rem;">Impact: {rec.get('impact', '')}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # ── Salary Insights ──
        with st.expander("View Salary Intelligence"):
            if st.button("Get Salary Estimate"):
                with st.spinner("Checking market records..."):
                    salary = get_salary_insights(st.session_state.job_text, st.session_state.resume_text)
                if salary:
                    usd = salary.get("estimated_range_usd", {})
                    inr = salary.get("estimated_range_inr", {})
                    col_sal1, col_sal2, col_sal3 = st.columns(3)
                    with col_sal1:
                        st.metric("USD Range", f"${usd.get('min', 0):,} - ${usd.get('max', 0):,}")
                    with col_sal2:
                        st.metric("INR Range", f"₹{inr.get('min', 0):,} - ₹{inr.get('max', 0):,}")
                    with col_sal3:
                        st.metric("Market Demand", f"{salary.get('market_demand', 'N/A').capitalize()}")
                    st.markdown('<div class="field-label" style="margin-top:0.5rem;">Negotiation notes</div>', unsafe_allow_html=True)
                    for tip in salary.get("negotiation_tips", []):
                        st.markdown(f"<div style='font-size:0.88rem; color:#232a1f; margin-top:0.3rem;'>&mdash; {tip}</div>", unsafe_allow_html=True)
                    st.markdown(f"<div style='font-size:0.85rem; color:#6b6355; margin-top:0.6rem; font-style:italic;'>{salary.get('role_growth_outlook', '')}</div>", unsafe_allow_html=True)

        # ── Export ──
        st.markdown('<hr class="stitch">', unsafe_allow_html=True)
        st.markdown('<div class="section-head">Take a Copy<span class="tag-no">Export</span></div>', unsafe_allow_html=True)
        col_exp1, col_exp2, col_exp3 = st.columns(3)
        with col_exp1:
            json_str = json.dumps(r, indent=2)
            st.download_button("Download JSON", json_str, "resumeiq_analysis.json", "application/json", use_container_width=True)
        with col_exp2:
            pdf_bytes = export_analysis_to_pdf(r, st.session_state.resume_text)
            if pdf_bytes:
                st.download_button("Download PDF Report", pdf_bytes, "resumeiq_report.pdf", "application/pdf", use_container_width=True)
        with col_exp3:
            summary = f"""ResumeIQ Case File Summary
Candidate: {r.get('candidate_name', 'N/A')}
Role: {r.get('role_title', 'N/A')}
Match Score: {r.get('match_score', 0)}%
ATS Score: {r.get('ats_score', 0)}%
Interview Probability: {r.get('interview_probability', 0)}%
Verdict: {r.get('job_fit_verdict', '')}
"""
            st.download_button("Download Summary TXT", summary, "resumeiq_summary.txt", "text/plain", use_container_width=True)

        # Navigation to other tools
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-head">Continue the Case<span class="tag-no">Other desk tools</span></div>', unsafe_allow_html=True)
        nav_cols = st.columns(3)
        with nav_cols[0]:
            if st.button("Prep Interview Questions", use_container_width=True):
                st.session_state.page = "interview_prep"
                st.rerun()
        with nav_cols[1]:
            if st.button("Build Career Roadmap", use_container_width=True):
                st.session_state.page = "career_roadmap"
                st.rerun()
        with nav_cols[2]:
            if st.button("Write Cover Letter", use_container_width=True):
                st.session_state.page = "cover_letter"
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)
