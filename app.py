import streamlit as st
from src.llm.gemini_client import get_llm
from src.pipelines.cag_pipeline import cag_pipeline
from src.documents.retriever import DocumentRetriever
from src.documents.loader import DocumentLoader
from src.config.settings import settings

st.set_page_config(page_title="CAG Gemini App", layout="wide")

# ============================================================================
# SIDEBAR: System Information & Document Management
# ============================================================================
with st.sidebar:
    st.header("📚 System Configuration")
    
    # Document Management
    st.subheader("📄 Documents")
    loader = DocumentLoader()
    docs = loader.load_documents()
    
    if docs:
        st.success(f"✓ {len(docs)} document(s) loaded")
        with st.expander("View Document Details"):
            for doc in docs:
                source = doc.metadata.get("source", "unknown")
                st.write(f"**{source}**")
                st.write(f"Preview: {doc.page_content[:150]}...")
    else:
        st.warning("No documents found in `data/documents/`")
        st.info("📌 Add .txt files to the `data/documents/` folder to enable RAG")
    
    # CAG Architecture Explanation
    st.subheader("🏗️ How CAG Works")
    st.markdown("""
    **CAG Pipeline:**
    1. **Cache Check** - Look for cached response
    2. **RAG Retrieval** - Find relevant documents
    3. **LLM Query** - Send query + doc context to Gemini
    4. **Cache Store** - Save response for next time
    
    **Why CAG?**
    - ⚡ **Fast**: Cache hits return instant answers
    - 💰 **Cheap**: Fewer API calls = lower costs
    - 🎯 **Smart**: Documents provide context for better answers
    """)

# ============================================================================
# MAIN INTERFACE
# ============================================================================
st.title("⚡ Cache-Augmented Generation (CAG)")
st.caption("**Fast. Cheap. Smart.** RAG + Cache + LLM = Intelligent Responses")
st.divider()

col1, col2 = st.columns([3, 1])
with col1:
    query = st.text_input("🔍 Ask something:", placeholder="Your question here...")
with col2:
    st.write("")  # Spacing
    show_details = st.checkbox("Show Details", value=False)

if query:
    with st.spinner("Processing..."):
        # Initialize retriever if documents exist
        retriever = None
        if docs:
            try:
                retriever = DocumentRetriever(settings.GOOGLE_API_KEY)
                retriever.initialize()
            except Exception as e:
                st.warning(f"Document retrieval unavailable: {e}")
        
        # Run CAG Pipeline
        llm = get_llm()
        result = cag_pipeline(query, llm, retriever=retriever)
    
    # Display Results
    st.divider()
    
    # Response Source Indicator
    col1, col2, col3 = st.columns(3)
    with col1:
        if result["source"] == "cache":
            st.success("⚡ **CACHE HIT** - Instant Response")
        else:
            st.info("🐢 **CACHE MISS** - LLM Generated")
    
    with col2:
        if result.get("documents_used"):
            st.info("📚 Documents Used")
        else:
            st.info("💬 LLM Only")
    
    with col3:
        st.empty()
    
    st.divider()
    
    # Main Answer
    st.subheader("💡 Answer")
    st.write(result["answer"])
    
    # Detailed View (Optional)
    if show_details:
        st.divider()
        st.subheader("📊 Pipeline Details")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Source:** " + result["source"].upper())
            st.write("**Documents Used:** " + ("Yes" if result.get("documents_used") else "No"))
        
        with col2:
            if result.get("document_context"):
                with st.expander("View Document Context"):
                    st.markdown(result["document_context"])
