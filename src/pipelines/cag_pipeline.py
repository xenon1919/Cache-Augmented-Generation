"""Cache-Augmented Generation Pipeline with RAG support."""
from src.utils.hashing import hash_query
from src.cache.cache_manager import CacheManager


def cag_pipeline(query, llm, retriever=None):
    """
    Cache-Augmented Generation Pipeline
    
    Flow:
    1. Check cache for exact query match → Return cached answer
    2. Retrieve relevant documents if available
    3. Enhance query with document context
    4. Query LLM with augmented context
    5. Cache the result for future use
    
    Args:
        query: User's question
        llm: Language model instance (Gemini)
        retriever: DocumentRetriever instance (optional)
    
    Returns:
        dict with answer, source, documents_used, and document_context
    """
    cache = CacheManager()
    key = hash_query(query)

    # Step 1: Check cache
    cached = cache.get(key)
    if cached:
        return {
            "answer": cached,
            "source": "cache",
            "documents_used": False,
            "document_context": None
        }

    # Step 2: Get document context (RAG)
    document_context = ""
    documents_used = False
    
    if retriever:
        try:
            document_context = retriever.get_context(query, k=3)
            if document_context:
                documents_used = True
        except Exception as e:
            print(f"Document retrieval error: {e}")

    # Step 3 & 4: Build enhanced prompt and call Gemini
    if document_context:
        enhanced_query = f"{document_context}\n\nBased on the above documents, answer: {query}"
    else:
        enhanced_query = query
    
    response = llm.invoke(enhanced_query)
    answer = response.content

    # Step 5: Cache the result
    cache.set(key, answer)

    return {
        "answer": answer,
        "source": "llm",
        "documents_used": documents_used,
        "document_context": document_context if documents_used else None
    }
