"""Document loader and processor for RAG system."""
import os
from pathlib import Path
from typing import List
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentLoader:
    """Load and process text documents."""
    
    def __init__(self, data_dir: str = "data/documents"):
        self.data_dir = data_dir
        self.documents = []
        self.chunks = []
        
    def load_documents(self) -> List:
        """Load all text files from data directory."""
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir, exist_ok=True)
            return []
        
        try:
            loader = DirectoryLoader(
                self.data_dir,
                glob="**/*.txt",
                loader_cls=TextLoader
            )
            self.documents = loader.load()
            return self.documents
        except Exception as e:
            print(f"Error loading documents: {e}")
            return []
    
    def split_documents(self, chunk_size: int = 1000, chunk_overlap: int = 200):
        """Split documents into chunks."""
        if not self.documents:
            return []
        
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", " ", ""]
        )
        
        self.chunks = splitter.split_documents(self.documents)
        return self.chunks
    
    def get_document_summaries(self) -> dict:
        """Get summary of loaded documents."""
        if not self.documents:
            return {"count": 0, "documents": []}
        
        summaries = {
            "count": len(self.documents),
            "documents": [
                {
                    "source": doc.metadata.get("source", "unknown"),
                    "content_preview": doc.page_content[:100] + "..."
                }
                for doc in self.documents
            ]
        }
        return summaries
