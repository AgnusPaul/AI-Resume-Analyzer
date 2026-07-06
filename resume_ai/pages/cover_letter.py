import streamlit as st
from utils.ai_engine import generate_cover_letter

def show_cover_letter():
    st.markdown('<div class="page-wrap">', unsafe_allow_html=True)
    st.markdown("""
    <div class="eyebrow">Desk Tool 04</div>
    <h1 style="font-size:1.9rem; font-weight:700; margin-bottom:0.3rem;">Cover Letter</h1>
    <p style="color: #6b6355; margin-bottom: 2rem; max-width:640px;">Drafted from your actual experience against this actual posting — never a fill-in-the-blank template.</p>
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
        tone = st.selectbox("Letter Tone", ["professional", "enthusiastic", "confident", "humble yet impressive", "creative"])
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        generate = st.button("Generate Cover Letter", use_container_width=True)

    if generate:
        with st.spinner("Drafting on letterhead..."):
            result = generate_cover_letter(st.session_state.resume_text, st.session_state.job_text, tone)
        if result:
            st.session_state.cover_letter = result
            st.success("Draft ready below.")

    cl = st.session_state.get("cover_letter", {})

    if cl:
        subject = cl.get("subject_line", "")
        letter = cl.get("cover_letter", "")
        selling_points = cl.get("key_selling_points", [])
        personalization = cl.get("personalization_notes", "")
        word_count = cl.get("word_count", 0)

        st.markdown("<br>", unsafe_allow_html=True)

        # Subject line
        if subject:
            st.markdown(f"""
            <div style="background: #f2ecdb; border: 1px solid #c9bd9c; border-radius: 2px; padding: 0.7rem 1rem; margin-bottom: 1rem; display: flex; align-items: center; gap: 0.75rem; flex-wrap:wrap;">
                <span class="field-label">Subject line</span>
                <span style="color:#232a1f; font-size:0.92rem;">{subject}</span>
            </div>
            """, unsafe_allow_html=True)

        # The letter
        if letter:
            st.markdown('<div class="section-head">The Draft<span class="tag-no">On letterhead</span></div>', unsafe_allow_html=True)
            st.markdown(f'<div class="letter-sheet">{letter}</div>', unsafe_allow_html=True)

            # Metadata row
            col_m1, col_m2 = st.columns(2)
            with col_m1:
                st.markdown(f'<div style="font-size:0.8rem; color:#6b6355; margin-top:0.6rem;">{word_count} words</div>', unsafe_allow_html=True)
            with col_m2:
                if personalization:
                    st.markdown(f'<div style="font-size:0.8rem; color:#6b6355; margin-top:0.6rem;">{personalization}</div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)

            # Selling points
            if selling_points:
                st.markdown('<div class="section-head">Selling Points Used<span class="tag-no">Cross-referenced</span></div>', unsafe_allow_html=True)
                for sp in selling_points:
                    st.markdown(f'<div style="display:flex;gap:0.5rem;align-items:flex-start;margin-bottom:0.35rem;"><span style="color:#2d3f56; font-family:\'IBM Plex Mono\',monospace;">&#9670;</span><span style="font-size:0.88rem;color:#232a1f;">{sp}</span></div>', unsafe_allow_html=True)
                st.markdown("<br>", unsafe_allow_html=True)

            # Edit area
            st.markdown('<div class="section-head">Amend Before Filing<span class="tag-no">Editable</span></div>', unsafe_allow_html=True)
            edited = st.text_area("Make any changes before downloading", value=letter, height=350, label_visibility="collapsed")

            # Downloads
            col_dl1, col_dl2 = st.columns(2)
            with col_dl1:
                full_text = f"Subject: {subject}\n\n{edited}"
                st.download_button("Download as TXT", full_text, "cover_letter.txt", "text/plain", use_container_width=True)
            with col_dl2:
                # Generate DOCX version
                try:
                    import docx
                    import io
                    doc = docx.Document()
                    doc.add_heading("Cover Letter", 0)
                    doc.add_paragraph(f"Subject: {subject}")
                    doc.add_paragraph("")
                    for para in edited.split("\n\n"):
                        if para.strip():
                            doc.add_paragraph(para.strip())
                    buf = io.BytesIO()
                    doc.save(buf)
                    st.download_button("Download as DOCX", buf.getvalue(), "cover_letter.docx",
                                       "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                                       use_container_width=True)
                except:
                    pass

    st.markdown('</div>', unsafe_allow_html=True)
