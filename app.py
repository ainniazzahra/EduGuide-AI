import streamlit as st

from utils.pdf_loader import load_pdf
from chains.summary_chain import summarize
from chains.qa_chain import ask_question
from chains.quiz_chain import generate_quiz
from chains.recommendation_chain import recommend

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EduGuide AI",
    page_icon="🎓",
    layout="centered"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* Header */
.hero {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}
.hero h1 {
    font-size: 2.8rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
}
.hero p {
    color: #94a3b8;
    font-size: 1rem;
}

/* Card container */
.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1.2rem;
    backdrop-filter: blur(10px);
}

/* Result box */
.result-box {
    background: rgba(167,139,250,0.08);
    border-left: 4px solid #a78bfa;
    border-radius: 0 12px 12px 0;
    padding: 1.2rem 1.5rem;
    color: #e2e8f0;
    line-height: 1.8;
    margin-top: 1rem;
}

/* Selectbox & input label */
label {
    color: #cbd5e1 !important;
    font-weight: 500 !important;
}

/* Selectbox */
.stSelectbox > div > div {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: white !important;
}

/* Text input */
.stTextInput > div > div > input {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    color: white !important;
    padding: 0.6rem 1rem !important;
}

/* File uploader */
.stFileUploader > div {
    background: rgba(255,255,255,0.05) !important;
    border: 2px dashed rgba(167,139,250,0.4) !important;
    border-radius: 14px !important;
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #3b82f6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.55rem 2rem !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    transition: opacity 0.2s !important;
    width: 100%;
}
.stButton > button:hover {
    opacity: 0.85 !important;
}

/* Spinner text */
.stSpinner > div {
    border-top-color: #a78bfa !important;
}

/* Warning / Error */
.stWarning, .stError {
    border-radius: 10px !important;
}

/* Hide streamlit branding */
#MainMenu, footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ── Hero Header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>🎓 EduGuide AI</h1>
    <p>Upload PDF materi belajarmu dan biarkan AI membantumu memahaminya</p>
</div>
""", unsafe_allow_html=True)

# ── Upload PDF ────────────────────────────────────────────────────────────────
st.markdown('<div class="card">', unsafe_allow_html=True)
pdf = st.file_uploader("📄 Upload PDF", type=["pdf"])
st.markdown('</div>', unsafe_allow_html=True)

if pdf:
    try:
        text = load_pdf(pdf)
    except Exception as e:
        st.error(f"Gagal membaca PDF: {e}")
        st.stop()

    if not text:
        st.warning(
            "Tidak ada teks yang bisa diekstrak dari PDF ini. "
            "Kemungkinan file berupa hasil scan/gambar tanpa lapisan teks."
        )
        st.stop()

    st.success(f"✅ PDF berhasil dimuat — {len(text):,} karakter")

    # ── Feature selector ──────────────────────────────────────────────────────
    st.markdown('<div class="card">', unsafe_allow_html=True)
    menu = st.selectbox(
        "🛠️ Pilih Fitur",
        ["Ringkasan", "Tanya Jawab", "Quiz", "Rekomendasi"],
        format_func=lambda x: {
            "Ringkasan":    "📝  Ringkasan",
            "Tanya Jawab":  "💬  Tanya Jawab",
            "Quiz":         "🧠  Quiz",
            "Rekomendasi":  "🔍  Rekomendasi",
        }[x]
    )
    st.markdown('</div>', unsafe_allow_html=True)

    # ── Ringkasan ─────────────────────────────────────────────────────────────
    if menu == "Ringkasan":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        if st.button("📝 Buat Ringkasan"):
            with st.spinner("Membuat ringkasan..."):
                try:
                    result = summarize(text)
                    st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Terjadi kesalahan: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Tanya Jawab ───────────────────────────────────────────────────────────
    elif menu == "Tanya Jawab":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        q = st.text_input("💬 Masukkan pertanyaan")
        if st.button("Jawab"):
            if not q.strip():
                st.warning("Pertanyaan tidak boleh kosong.")
            else:
                with st.spinner("Mencari jawaban..."):
                    try:
                        result = ask_question(text, q)
                        st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.error(f"Terjadi kesalahan: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Quiz ──────────────────────────────────────────────────────────────────
    elif menu == "Quiz":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        if st.button("🧠 Generate Quiz"):
            with st.spinner("Membuat quiz..."):
                try:
                    result = generate_quiz(text)
                    st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Terjadi kesalahan: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Rekomendasi ───────────────────────────────────────────────────────────
    elif menu == "Rekomendasi":
        st.markdown('<div class="card">', unsafe_allow_html=True)
        if st.button("🔍 Susun Rekomendasi"):
            with st.spinner("Menyusun rekomendasi..."):
                try:
                    result = recommend(text)
                    st.markdown(f'<div class="result-box">{result}</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Terjadi kesalahan: {e}")
        st.markdown('</div>', unsafe_allow_html=True)