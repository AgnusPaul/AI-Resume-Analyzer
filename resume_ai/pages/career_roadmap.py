import streamlit as st
from utils.ai_engine import generate_career_roadmap

def show_career_roadmap():
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="eyebrow">Desk Tool 03</div>
    <h1 style="font-size:1.9rem; font-weight:700; margin-bottom:0.3rem;">Career Roadmap</h1>
    <p style="color: #6b6355; margin-bottom: 2rem; max-width:640px;">A phased plan to close the gap between the file you have and the file the role wants.</p>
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
        timeline = st.select_slider("Learning Timeline", options=["1 month", "3 months", "6 months", "12 months"], value="3 months")
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        generate = st.button("Build Roadmap", use_container_width=True)

    if generate:
        with st.spinner("Charting the route..."):
            roadmap = generate_career_roadmap(st.session_state.resume_text, st.session_state.job_text, timeline)
        if roadmap:
            st.session_state.roadmap = roadmap
            st.success("Roadmap filed.")

    roadmap = st.session_state.get("roadmap", {})

    if roadmap:
        st.markdown("<br>", unsafe_allow_html=True)
        # Gap summary
        gap = roadmap.get("gap_summary", "")
        if gap:
            st.markdown(f"""
            <div class="callout callout-info" style="margin-bottom: 1.75rem;">
                <div class="callout-title">Gap analysis</div>
                <div class="callout-body">{gap}</div>
            </div>
            """, unsafe_allow_html=True)

        # Quick wins
        quick_wins = roadmap.get("quick_wins", [])
        if quick_wins:
            st.markdown('<div class="section-head">Quick Wins — This Week<span class="tag-no">Do first</span></div>', unsafe_allow_html=True)
            for qw in quick_wins:
                st.markdown(f"""<div style="display:flex; gap:0.5rem; align-items:center; margin-bottom:0.4rem;">
                    <span style="color:#3f5d3a; font-family:'IBM Plex Mono',monospace;">&rarr;</span>
                    <span style="font-size:0.9rem; color:#232a1f;">{qw}</span>
                </div>""", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # Phases
        phases = roadmap.get("phases", [])
        if phases:
            st.markdown('<div class="section-head">Learning Phases<span class="tag-no">Timeline</span></div>', unsafe_allow_html=True)
            for phase in phases:
                phase_num = phase.get("phase", "")
                title = phase.get("title", "")
                duration = phase.get("duration", "")
                focus = phase.get("focus", "")
                milestone = phase.get("milestone", "")
                tasks = phase.get("tasks", [])

                with st.expander(f"Phase {phase_num}: {title} · {duration}"):
                    if focus:
                        st.markdown(f'<div class="callout callout-info" style="margin-bottom:1rem;"><div class="callout-title">Focus</div><span class="callout-body">{focus}</span></div>', unsafe_allow_html=True)

                    for task in tasks:
                        priority = task.get("priority", "medium")
                        st.markdown(f"""
                        <div class="priority-row {priority}">
                            <span class="priority-chip">{priority}</span>
                            <div>
                                <span style="font-size:0.9rem; color:#232a1f;">{task.get('task', '')}</span>
                                <div style="font-size:0.8rem; color:#6b6355; margin-top:0.2rem;">{task.get('resource', '')} · {task.get('hours_per_week', 0)} hrs/week</div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                    if milestone:
                        st.markdown(f'<div class="callout callout-good" style="margin-top:0.75rem;"><div class="callout-title">Milestone</div><span class="callout-body">{milestone}</span></div>', unsafe_allow_html=True)

        # Certifications
        certs = roadmap.get("certifications", [])
        if certs:
            st.markdown('<div class="section-head">Recommended Certifications<span class="tag-no">Optional filing</span></div>', unsafe_allow_html=True)
            for cert in certs:
                cost_word = "free" if cert.get("cost") == "free" else "paid"
                st.markdown(f"""
                <div style="background:#f2ecdb; border:1px solid #c9bd9c; border-radius:2px; padding:0.85rem 1rem; margin-bottom:0.5rem; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:0.5rem;">
                    <div>
                        <div style="font-weight:600; color:#232a1f;">{cert.get('name', '')}</div>
                        <div style="font-size:0.8rem; color:#6b6355;">{cert.get('provider', '')} · {cert.get('duration', '')}</div>
                        <div style="font-size:0.82rem; color:#232a1f; margin-top:0.2rem;">{cert.get('relevance', '')}</div>
                    </div>
                    <span class="field-label" style="color:{'#3f5d3a' if cert.get('cost')=='free' else '#96701c'};">{cost_word}</span>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # Projects to build
        projects = roadmap.get("projects_to_build", [])
        if projects:
            st.markdown('<div class="section-head">Projects to Build<span class="tag-no">Portfolio evidence</span></div>', unsafe_allow_html=True)
            for proj in projects:
                diff = proj.get("difficulty", "medium")
                st.markdown(f"""
                <div style="background:#f2ecdb; border:1px solid #c9bd9c; border-radius:2px; padding:0.85rem 1rem; margin-bottom:0.5rem;">
                    <div style="display:flex; justify-content:space-between; align-items:flex-start;">
                        <div style="font-weight:600; color:#232a1f;">{proj.get('name', '')}</div>
                        <span class="field-label">{diff}</span>
                    </div>
                    <div style="font-size:0.85rem; color:#6b6355; margin-top:0.25rem;">{proj.get('description', '')}</div>
                    <div style="margin-top:0.5rem;">{''.join([f"<span class='tag tag-bonus'>{s}</span>" for s in proj.get('skills_demonstrated',[])])}</div>
                </div>
                """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # Networking tips
        tips = roadmap.get("networking_tips", [])
        if tips:
            st.markdown('<div class="section-head">Networking Notes<span class="tag-no">Margin notes</span></div>', unsafe_allow_html=True)
            for tip in tips:
                st.markdown(f'<div style="font-size:0.9rem; color:#232a1f; margin-bottom:0.4rem; padding-left:0.6rem; border-left:2px solid #9c3a2e;">{tip}</div>', unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)

        # Expected outcome
        outcome = roadmap.get("expected_outcome", "")
        if outcome:
            st.markdown(f"""
            <div class="callout callout-good" style="text-align:center;">
                <div class="callout-title">Expected outcome</div>
                <div class="callout-body" style="font-size:1rem;">{outcome}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
