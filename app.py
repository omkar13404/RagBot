"""Streamlit RAG Chatbot Application."""

import streamlit as st
import tempfile
from pathlib import Path
from src.document_loader import load_and_process_file
from src.rag_chain import RAGChain
import config


def initialize_session_state():
    """Initialize Streamlit session state."""
    if "rag_chain" not in st.session_state:
        st.session_state.rag_chain = RAGChain()
    
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []
    
    if "documents_loaded" not in st.session_state:
        st.session_state.documents_loaded = False


def display_chat_history():
    """Display chat history."""
    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])


def handle_file_upload():
    """Handle document upload."""
    st.sidebar.markdown("### 📄 Upload Documents")
    
    uploaded_files = st.sidebar.file_uploader(
        "Upload PDF or TXT files",
        type=["pdf", "txt", "md"],
        accept_multiple_files=True
    )
    
    if uploaded_files and st.sidebar.button("Process Documents"):
        with st.spinner("Processing documents..."):
            try:
                for uploaded_file in uploaded_files:
                    # Save temporarily
                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=Path(uploaded_file.name).suffix
                    ) as tmp_file:
                        tmp_file.write(uploaded_file.getbuffer())
                        tmp_path = tmp_file.name
                    
                    # Load and process
                    documents = load_and_process_file(tmp_path)
                    st.session_state.rag_chain.add_documents(documents)
                    
                    # Cleanup
                    Path(tmp_path).unlink()
                
                st.session_state.documents_loaded = True
                st.sidebar.success("✅ Documents processed successfully!")
            
            except Exception as e:
                st.sidebar.error(f"Error processing documents: {str(e)}")


def main():
    """Main application."""
    st.set_page_config(
        page_title="RAG Chatbot",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 RAG Chatbot")
    st.markdown("Ask questions about your uploaded documents!")
    
    initialize_session_state()
    
    # Sidebar
    with st.sidebar:
        st.markdown("## Configuration")
        st.info(
            f"**Provider:** {config.MODEL_PROVIDER.upper()}\n\n"
            f"**Model:** {config.LLM_MODEL}\n\n"
            f"**Embedding Model:** {config.EMBEDDING_MODEL.split('/')[-1]}"
        )
        
        handle_file_upload()
        
        if st.session_state.documents_loaded:
            st.success("📚 Documents loaded")
    
    # Main chat area
    col1, col2 = st.columns([4, 1])
    
    with col1:
        if not st.session_state.documents_loaded:
            st.warning("⚠️ Please upload documents to start chatting.")
        else:
            display_chat_history()
    
    # Chat input
    if st.session_state.documents_loaded:
        user_input = st.chat_input("Ask a question about your documents...")
        
        if user_input:
            # Add user message to history
            st.session_state.chat_history.append({
                "role": "user",
                "content": user_input
            })
            
            # Get response
            with st.spinner("Thinking..."):
                response = st.session_state.rag_chain.query(user_input)
                answer = response.get("result", "No answer found.")
                sources = response.get("source_documents", [])
            
            # Add assistant message to history
            st.session_state.chat_history.append({
                "role": "assistant",
                "content": answer
            })
            
            # Display sources
            if sources:
                with st.expander("📖 Sources"):
                    for i, doc in enumerate(sources, 1):
                        st.markdown(f"**Source {i}:**")
                        st.markdown(f"_{doc.metadata.get('source', 'Unknown')}_")
                        st.text(doc.page_content[:200] + "...")
            
            st.rerun()


if __name__ == "__main__":
    main()
