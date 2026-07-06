import streamlit as st
from utils.storage import list_reports, load_report, delete_report
from utils.scoring import callout_class

def show_history():
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="eyebrow">Records Room</div>
    <h1 style="font-size:1.9rem; font-weight:700; margin-bottom:0.3rem;">Case History</h1>
    <p style="color: #6b6355; margin-bottom: 2rem; max-width:640px;">Every completed analysis is filed here automatically. Reopen one to pick up where you left off.</p>
    """, unsafe_allow_html=True)

    reports = list_reports()

    if not reports:
        st.markdown("""
        <div class="callout callout-info">
            <div class="callout-title">Nothing on file yet</div>
            <div class="callout-body">Run an analysis in the Analyzer and it will be archived here automatically.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Go to Analyzer"):
            st.session_state.page = "analyzer"
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)
        return

    st.markdown(f'<div class="field-label">{len(reports)} case(s) on file</div><br>', unsafe_allow_html=True)

    for r in reports:
        level = r.get("suitability_level", "n/a")
        col1, col2, col3, col4 = st.columns([3, 2, 1, 2])
        with col1:
            st.markdown(f"""
            <div style="font-weight:600; color:#232a1f; font-family:'Fraunces',serif;">{r['candidate_name']}</div>
            <div style="font-size:0.8rem; color:#6b6355;">{r['role_title']}</div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f'<div class="callout {callout_class(level)}" style="display:inline-block; padding:0.2rem 0.6rem;"><span style="font-family:\'IBM Plex Mono\',monospace; font-size:0.72rem; text-transform:uppercase; font-weight:700;">{level}</span></div>', unsafe_allow_html=True)
        with col3:
            st.markdown(f'<div style="font-family:\'Fraunces\',serif; font-weight:700; font-size:1.2rem;">{r["match_score"]}</div>', unsafe_allow_html=True)
        with col4:
            b1, b2 = st.columns(2)
            with b1:
                if st.button("Reopen", key=f"open_{r['filename']}", use_container_width=True):
                    st.session_state.analysis_result = load_report(r["filename"])
                    st.session_state.page = "analyzer"
                    st.rerun()
            with b2:
                if st.button("Delete", key=f"del_{r['filename']}", use_container_width=True):
                    delete_report(r["filename"])
                    st.rerun()
        st.markdown('<hr class="stitch" style="margin: 1rem 0;">', unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)
