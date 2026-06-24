"""FAISS Vector Store management."""

import os
from typing import List
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from src.embeddings_manager import EmbeddingsManager
import config


class VectorStoreManager:
    """Manages FAISS vector store operations."""
    
    def __init__(self):
        """Initialize vector store manager."""
        self.embeddings_manager = EmbeddingsManager()
        self.vector_store_path = os.path.join(
            config.VECTOR_STORE_PATH,
            config.FAISS_INDEX_NAME
        )
        self.vector_store = None
        self._load_or_create_vector_store()
    
    def _load_or_create_vector_store(self):
        """Load existing vector store or create a new one."""
        if os.path.exists(self.vector_store_path):
            try:
                self.vector_store = FAISS.load_local(
                    self.vector_store_path,
                    self.embeddings_manager.get_embeddings()
                )
            except Exception as e:
                print(f"Error loading vector store: {e}. Creating new one.")
                self.vector_store = None
        else:
            self.vector_store = None
    
    def add_documents(self, documents: List[Document]):
        """Add documents to vector store."""
        if self.vector_store is None:
            self.vector_store = FAISS.from_documents(
                documents,
                self.embeddings_manager.get_embeddings()
            )
        else:
            self.vector_store.add_documents(documents)
        
        self.save_vector_store()
    
    def search(self, query: str, k: int = 4) -> List[Document]:
        """Search for relevant documents."""
        if self.vector_store is None:
            return []
        
        results = self.vector_store.similarity_search(query, k=k)
        return results
    
    def save_vector_store(self):
        """Save vector store to disk."""
        if self.vector_store is not None:
            self.vector_store.save_local(self.vector_store_path)
    
    def get_vector_store(self):
        """Get the vector store instance."""
        return self.vector_store
