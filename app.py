# app.py
# ==========================================
# TEXT SUMMARIZER - STREAMLIT VERSION
# TextRank + Sumy
# ==========================================

import streamlit as st
import nltk

# ==========================================
# DOWNLOAD NLTK RESOURCE
# ==========================================
nltk.download("punkt")
nltk.download("punkt_tab")

# ==========================================
# IMPORT LIBRARY
# ==========================================
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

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
# INPUT TEXT
# ==========================================
text = st.text_area(
    "Masukkan Artikel:",
    height=300,
    placeholder="Paste berita atau artikel panjang di sini..."
)

# ==========================================
# SLIDER
# ==========================================
num_sentences = st.slider(
    "Jumlah Kalimat Ringkasan:",
    min_value=1,
    max_value=10,
    value=3
)

# ==========================================
# SUMMARIZATION FUNCTION
# ==========================================
def textrank_summary(text, n=3):

    summarizer = TextRankSummarizer()

    parser = PlaintextParser.from_string(
        text,
        Tokenizer("english")
    )

    summary = summarizer(parser.document, n)

    result = " ".join([str(sentence) for sentence in summary])

    return result

# ==========================================
# BUTTON
# ==========================================
if st.button("🚀 Summarize"):

    if text.strip() == "":
        st.warning("Masukkan teks terlebih dahulu.")

    else:
        with st.spinner("Sedang membuat ringkasan..."):

            try:
                result = textrank_summary(text, num_sentences)

                st.subheader("📌 Hasil Ringkasan")
                st.success(result)

            except Exception as e:
                st.error(f"Terjadi error: {e}")

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.caption("Built with Python + Streamlit + TextRank")
