import io
import re
import streamlit as st

def extract_text_from_pdf(uploaded_file) -> str:
    """Extract text from PDF using PyMuPDF."""
    try:
        import fitz  # PyMuPDF
        file_bytes = uploaded_file.read()
        doc = fitz.open(stream=file_bytes, filetype="pdf")
        text = ""
        for page in doc:
            text += page.get_text()
        doc.close()
        return clean_text(text)
    except ImportError:
        st.error("PyMuPDF not installed. Run: pip install pymupdf")
        return ""
    except Exception as e:
        st.error(f"PDF extraction error: {e}")
        return ""

def extract_text_from_docx(uploaded_file) -> str:
    """Extract text from DOCX."""
    try:
        import docx
        file_bytes = uploaded_file.read()
        doc = docx.Document(io.BytesIO(file_bytes))
        text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
        return clean_text(text)
    except ImportError:
        st.error("python-docx not installed. Run: pip install python-docx")
        return ""
    except Exception as e:
        st.error(f"DOCX extraction error: {e}")
        return ""

def clean_text(text: str) -> str:
    """Clean and normalize extracted text."""
    # Remove excessive whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' {2,}', ' ', text)
    # Remove non-printable characters
    text = re.sub(r'[^\x20-\x7E\n]', ' ', text)
    return text.strip()

def extract_text(uploaded_file) -> str:
    """Auto-detect file type and extract text."""
    if uploaded_file is None:
        return ""
    name = uploaded_file.name.lower()
    if name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)
    elif name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)
    elif name.endswith(".txt"):
        return uploaded_file.read().decode("utf-8", errors="ignore")
    else:
        st.warning("Unsupported file type. Please upload PDF, DOCX, or TXT.")
        return ""

def export_analysis_to_pdf(analysis: dict, resume_text: str) -> bytes:
    """Generate a downloadable PDF report of the analysis."""
    try:
        import fitz
        doc = fitz.open()
        page = doc.new_page()

        y = 50
        page.insert_text((50, y), "ResumeIQ — Case File Report", fontsize=18, color=(0.14, 0.16, 0.12))
        y += 30
        page.insert_text((50, y), f"Candidate: {analysis.get('candidate_name', 'N/A')}", fontsize=11)
        y += 20
        page.insert_text((50, y), f"Role: {analysis.get('role_title', 'N/A')}", fontsize=11)
        y += 20
        page.insert_text((50, y), f"Match Score: {analysis.get('match_score', 0)}%", fontsize=11, color=(0.25, 0.36, 0.23))
        y += 20
        page.insert_text((50, y), f"ATS Score: {analysis.get('ats_score', 0)}%", fontsize=11)
        y += 20
        page.insert_text((50, y), f"Interview Probability: {analysis.get('interview_probability', 0)}%", fontsize=11)
        y += 30

        page.insert_text((50, y), "Matched Skills:", fontsize=12, color=(0.25, 0.36, 0.23))
        y += 18
        skills = ", ".join(analysis.get("matched_skills", []))
        page.insert_text((50, y), skills[:100], fontsize=10)
        y += 20

        page.insert_text((50, y), "Missing Skills:", fontsize=12, color=(0.61, 0.23, 0.18))
        y += 18
        missing = ", ".join(analysis.get("missing_skills", []))
        page.insert_text((50, y), missing[:100], fontsize=10)
        y += 20

        page.insert_text((50, y), "Top Recommendations:", fontsize=12)
        y += 18
        for rec in analysis.get("top_recommendations", [])[:5]:
            page.insert_text((50, y), f"• {rec.get('action', '')[:80]}", fontsize=10)
            y += 16

        pdf_bytes = doc.write()
        doc.close()
        return pdf_bytes
    except Exception as e:
        return b""
