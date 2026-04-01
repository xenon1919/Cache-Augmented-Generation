"""Document retriever using embeddings and vector search."""
from typing import List, Optional
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from src.documents.loader import DocumentLoader


class DocumentRetriever:
    """Retrieve relevant documents based on query."""
    
    def __init__(self, google_api_key: str):
        self.google_api_key = google_api_key
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/embedding-001",
            google_api_key=google_api_key
        )
        self.vector_store = None
        self.loader = DocumentLoader()
        
    def initialize(self) -> bool:
        """Load documents and create vector store."""
        documents = self.loader.load_documents()
        
        if not documents:
            print("No documents found to index")
            return False
        
        chunks = self.loader.split_documents()
        
        if not chunks:
            print("Failed to chunk documents")
            return False
        
        try:
            self.vector_store = FAISS.from_documents(
                chunks,
                self.embeddings
            )
            print(f"✓ Indexed {len(chunks)} document chunks")
            return True
        except Exception as e:
            print(f"Error creating vector store: {e}")
            return False
    
    def retrieve(self, query: str, k: int = 3) -> List[Document]:
        """Retrieve top-k relevant documents for query."""
        if not self.vector_store:
            return []
        
        try:
            results = self.vector_store.similarity_search(query, k=k)
            return results
        except Exception as e:
            print(f"Error retrieving documents: {e}")
            return []
    
    def get_context(self, query: str, k: int = 3) -> str:
        """Get formatted context from retrieved documents."""
        docs = self.retrieve(query, k=k)
        
        if not docs:
            return ""
        
        context = "## Relevant Document Context:\n\n"
        for i, doc in enumerate(docs, 1):
            source = doc.metadata.get("source", "unknown")
            context += f"**Document {i} ({source}):**\n{doc.page_content}\n\n"
        
        return context
