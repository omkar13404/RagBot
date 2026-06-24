"""RAG Chain implementation."""

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from src.vector_store import VectorStoreManager
from src.llm_manager import LLMManager


class RAGChain:
    """Implements the RAG (Retrieval Augmented Generation) chain."""
    
    def __init__(self):
        """Initialize RAG chain."""
        self.vector_store_manager = VectorStoreManager()
        self.llm_manager = LLMManager()
        self.chain = self._create_chain()
    
    def _create_chain(self):
        """Create RAG chain with custom prompt."""
        prompt_template = """Use the following pieces of context to answer the user's question. 
If you don't know the answer based on the context, say so clearly.

Context:
{context}

Question: {question}

Helpful Answer:"""
        
        prompt = PromptTemplate(
            template=prompt_template,
            input_variables=["context", "question"]
        )
        
        if self.vector_store_manager.get_vector_store() is None:
            return None
        
        # Create a simple retrieval-augmented chain
        retriever = self.vector_store_manager.get_vector_store().as_retriever(search_kwargs={"k": 4})
        llm = self.llm_manager.get_llm()
        
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        chain = (
            {
                "context": retriever | format_docs,
                "question": RunnablePassthrough()
            }
            | prompt
            | llm
            | StrOutputParser()
        )
        
        return {"chain": chain, "retriever": retriever}
    
    def query(self, question: str) -> dict:
        """Query the RAG chain."""
        if self.chain is None:
            return {
                "result": "No documents loaded. Please upload documents first.",
                "source_documents": []
            }
        
        try:
            chain = self.chain["chain"]
            retriever = self.chain["retriever"]
            
            # Get answer
            result = chain.invoke(question)
            
            # Get source documents
            source_docs = retriever.invoke(question)
            
            return {
                "result": result,
                "source_documents": source_docs
            }
        except Exception as e:
            return {
                "result": f"Error processing query: {str(e)}",
                "source_documents": []
            }
    
    def add_documents(self, documents):
        """Add documents to RAG chain."""
        self.vector_store_manager.add_documents(documents)
        # Recreate chain with updated vector store
        self.chain = self._create_chain()
