# app.py
# ==========================================
# INDONESIAN TEXT SUMMARIZER - TEXTRANK
# Deploy with Streamlit
# ==========================================

import streamlit as st
import nltk

from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

# Download punkt tokenizer
nltk.download('punkt')

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Text Summarizer",
    page_icon="📰",
    layout="centered"
)

# ==========================================
# TITLE
# ==========================================

st.title("📰 Indonesian Text Summarizer")
st.write("Ringkas artikel berita otomatis menggunakan algoritma TextRank.")

# ==========================================
# INPUT
# ==========================================

text = st.text_area(
    "Masukkan Artikel:",
    height=300,
    placeholder="Paste berita atau artikel panjang di sini..."
)

num_sentences = st.slider(
    "Jumlah Kalimat Ringkasan:",
    min_value=1,
    max_value=10,
    value=3
)

# ==========================================
# FUNCTION SUMMARIZE
# ==========================================

def textrank_summary(text, n=3):
    summarizer = TextRankSummarizer()

    parser = PlaintextParser.from_string(
        text,
        Tokenizer("english")
    )

    summary = summarizer(parser.document, n)

    return " ".join([str(sentence) for sentence in summary])

# ==========================================
# BUTTON
# ==========================================

if st.button("🚀 Summarize"):

    if len(text.strip()) == 0:
        st.warning("Masukkan teks terlebih dahulu.")
    
    else:
        with st.spinner("Sedang membuat ringkasan..."):
            result = textrank_summary(text, num_sentences)

        st.subheader("📌 Hasil Ringkasan")
        st.success(result)

# ==========================================
# FOOTER
# ==========================================

st.markdown("---")
st.caption("Built with Python + Streamlit + TextRank")
