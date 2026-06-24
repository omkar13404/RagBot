"""Embeddings management using Hugging Face."""

from langchain_community.embeddings import HuggingFaceEmbeddings
import config


class EmbeddingsManager:
    """Manages embeddings creation and retrieval."""
    
    def __init__(self):
        """Initialize embeddings manager."""
        self.embeddings = HuggingFaceEmbeddings(
            model_name=config.EMBEDDING_MODEL,
            model_kwargs={"device": "cpu"}  # Use GPU if available: "cuda"
        )
    
    def get_embeddings(self):
        """Get embeddings instance."""
        return self.embeddings
