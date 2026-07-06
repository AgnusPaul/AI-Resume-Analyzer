import streamlit as st

def show_home():
    st.markdown("""
    <div class="page-wrap">

    <!-- Hero -->
    <div style="padding: 2.5rem 0 3rem; max-width: 720px;">
        <div class="eyebrow">Intake Form &nbsp;·&nbsp; Opened Today</div>
        <h1 style="font-size: clamp(2.1rem, 4.4vw, 3.3rem); font-weight: 700; line-height: 1.12; margin: 0 0 1.1rem;">
            Every résumé gets<br>read by <em style="font-style:italic; color:#9c3a2e;">someone.</em><br>
            Make sure it survives.
        </h1>
        <p style="font-size: 1.05rem; color: #6b6355; max-width: 540px; margin: 0 0 2rem; line-height: 1.7;">
            Hand your résumé and the job posting to the desk. It gets scored, annotated,
            and stamped across eight dimensions — same rigour a sharp recruiter would
            apply, minus the guesswork, minus the wait.
        </p>
    </div>

    <!-- Case stats, stamped ledger style -->
    <div style="display: flex; gap: 0; border-top: 1px solid #c9bd9c; border-bottom: 1px solid #c9bd9c; margin-bottom: 3.5rem; flex-wrap: wrap;">
        <div style="flex:1; min-width:140px; padding: 1rem 1.4rem; border-right: 1px solid #c9bd9c;">
            <div style="font-family:'Fraunces',serif; font-size:1.7rem; font-weight:700; color:#232a1f;">08</div>
            <div class="field-label">Dimensions scored</div>
        </div>
        <div style="flex:1; min-width:140px; padding: 1rem 1.4rem; border-right: 1px solid #c9bd9c;">
            <div style="font-family:'Fraunces',serif; font-size:1.7rem; font-weight:700; color:#232a1f;">05</div>
            <div class="field-label">Desk tools on file</div>
        </div>
        <div style="flex:1; min-width:140px; padding: 1rem 1.4rem; border-right: 1px solid #c9bd9c;">
            <div style="font-family:'Fraunces',serif; font-size:1.7rem; font-weight:700; color:#232a1f;">00</div>
            <div class="field-label">Records retained</div>
        </div>
        <div style="flex:1; min-width:140px; padding: 1rem 1.4rem;">
            <div style="font-family:'Fraunces',serif; font-size:1.7rem; font-weight:700; color:#232a1f;">&infin;</div>
            <div class="field-label">Cases reopened</div>
        </div>
    </div>

    <!-- Features Grid -->
    <div class="section-head">What's on the desk<span class="tag-no">Services · A–F</span></div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 3rem;">

        <div class="index-card">
            <div class="index-card-mark">Exhibit A</div>
            <div class="index-card-title">Deep Match Analysis</div>
            <div class="index-card-body">Scored across eight dimensions — ATS compatibility, skill match, readability, impact, keywords, and more. Real numbers, not gut feel.</div>
        </div>

        <div class="index-card">
            <div class="index-card-mark">Exhibit B</div>
            <div class="index-card-title">Bullet Point Rewriter</div>
            <div class="index-card-body">Weak bullets get struck through and rewritten as quantified, keyword-rich statements that pass the scanner and impress the human after it.</div>
        </div>

        <div class="index-card">
            <div class="index-card-mark">Exhibit C</div>
            <div class="index-card-title">Interview Prep</div>
            <div class="index-card-body">Behavioural, technical, and deliberately tricky questions, pulled from your actual résumé and this actual job — never a generic bank.</div>
        </div>

        <div class="index-card">
            <div class="index-card-mark">Exhibit D</div>
            <div class="index-card-title">Career Roadmap</div>
            <div class="index-card-body">A phased plan of courses, certifications, and projects built to close the specific gap between your file and the role.</div>
        </div>

        <div class="index-card">
            <div class="index-card-mark">Exhibit E</div>
            <div class="index-card-title">Cover Letter Draft</div>
            <div class="index-card-body">A tailored letter that references your actual experience and reads like you wrote it on your best day, not a template's.</div>
        </div>

        <div class="index-card">
            <div class="index-card-mark">Exhibit F</div>
            <div class="index-card-title">Salary Intelligence</div>
            <div class="index-card-body">Estimated ranges in USD and INR, with negotiation notes and demand signals for the role and your profile.</div>
        </div>

    </div>

    <!-- How it works -->
    <div class="section-head">How a case moves through the desk<span class="tag-no">Procedure</span></div>
    <div style="display: flex; gap: 0; flex-wrap: wrap; margin-bottom: 1rem;">
        <div style="flex: 1; min-width: 190px; padding: 0.25rem 1.5rem 0.25rem 0; border-right: 1px dashed #c9bd9c;">
            <div style="font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:0.85rem; color:#9c3a2e; margin-bottom:0.4rem;">STEP 01</div>
            <div style="font-weight:600; font-size:0.92rem; margin-bottom:0.3rem;">File the résumé</div>
            <div style="font-size:0.82rem; color:#6b6355;">PDF, DOCX, or pasted text</div>
        </div>
        <div style="flex: 1; min-width: 190px; padding: 0.25rem 1.5rem; border-right: 1px dashed #c9bd9c;">
            <div style="font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:0.85rem; color:#9c3a2e; margin-bottom:0.4rem;">STEP 02</div>
            <div style="font-weight:600; font-size:0.92rem; margin-bottom:0.3rem;">Attach the posting</div>
            <div style="font-size:0.82rem; color:#6b6355;">From any job board</div>
        </div>
        <div style="flex: 1; min-width: 190px; padding: 0.25rem 1.5rem; border-right: 1px dashed #c9bd9c;">
            <div style="font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:0.85rem; color:#9c3a2e; margin-bottom:0.4rem;">STEP 03</div>
            <div style="font-weight:600; font-size:0.92rem; margin-bottom:0.3rem;">Desk reviews the case</div>
            <div style="font-size:0.82rem; color:#6b6355;">Scores, gaps, rewrites</div>
        </div>
        <div style="flex: 1; min-width: 190px; padding: 0.25rem 0 0.25rem 1.5rem;">
            <div style="font-family:'IBM Plex Mono',monospace; font-weight:700; font-size:0.85rem; color:#9c3a2e; margin-bottom:0.4rem;">STEP 04</div>
            <div style="font-weight:600; font-size:0.92rem; margin-bottom:0.3rem;">Apply with confidence</div>
            <div style="font-size:0.82rem; color:#6b6355;">Land more interviews</div>
        </div>
    </div>

    </div>
    """, unsafe_allow_html=True)

    # CTA
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("Open a Case File", use_container_width=True):
            st.session_state.page = "analyzer"
            st.rerun()
