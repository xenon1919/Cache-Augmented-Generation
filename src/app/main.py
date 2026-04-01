import streamlit as st
from src.llm.gemini_client import get_llm
from src.pipelines.cag_pipeline import cag_pipeline

st.set_page_config(page_title="CAG Gemini App", layout="wide")

st.title("⚡ Cache-Augmented Generation (Gemini)")
st.caption("Fast. Cheap. Smarter than your average chatbot.")

query = st.text_input("Ask something:")

if query:
    llm = get_llm()

    result = cag_pipeline(query, llm)

    if result["source"] == "cache":
        st.success("⚡ Cache Hit (instant response)")
    else:
        st.warning("🐢 Cache Miss (LLM used)")

    st.write(result["answer"])