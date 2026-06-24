# RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, FAISS, and Streamlit. It allows you to upload documents and ask questions about their contents.

## Tech Stack

- **Framework:** Streamlit
- **LLM Orchestration:** LangChain
- **Vector Store:** FAISS (Facebook AI Similarity Search)
- **Embeddings:** Hugging Face Embeddings
- **LLM Provider:** OpenAI or Google Gemini
- **Document Processing:** PyPDF2, langchain loaders

## Features

- 📄 Upload PDF, TXT, and Markdown files
- 🔍 Semantic search with FAISS vector store
- 💬 Interactive chat interface
- 📖 Source document references
- 🔄 Support for multiple LLM providers (OpenAI/Google)
- 💾 Persistent vector store

## Setup

### 1. Clone and Install Dependencies

```bash
cd rag-chatbot
pip install -r requirements.txt
```

### 2. Configure API Keys

Copy `.env.example` to `.env` and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```
OPENAI_API_KEY=your_key_here
# OR
GOOGLE_API_KEY=your_key_here

MODEL_PROVIDER=openai  # or 'google'
LLM_MODEL=gpt-3.5-turbo  # or 'gemini-pro'
```

### 3. Run the Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## Usage

1. **Upload Documents:** Use the sidebar to upload PDF or TXT files
2. **Process:** Click "Process Documents" to embed and index them
3. **Chat:** Ask questions about your documents in the chat box
4. **View Sources:** Expand the "Sources" section to see relevant document excerpts

## Project Structure

```
rag-chatbot/
├── app.py                 # Main Streamlit application
├── config.py             # Configuration management
├── requirements.txt      # Dependencies
├── .env.example         # Environment variables template
├── .gitignore           # Git ignore rules
├── README.md            # This file
└── src/
    ├── document_loader.py    # Document loading and processing
    ├── embeddings_manager.py # Hugging Face embeddings
    ├── vector_store.py       # FAISS vector store management
    ├── llm_manager.py        # LLM provider initialization
    └── rag_chain.py          # RAG chain implementation
```

## Configuration

Edit `config.py` to customize:

- **Chunk Size:** Text split size for embeddings
- **Chunk Overlap:** Overlap between chunks
- **Embedding Model:** Default: `sentence-transformers/all-MiniLM-L6-v2`
- **Vector Store Path:** Where FAISS index is stored

## Supported File Formats

- **PDF** (.pdf)
- **Text** (.txt)
- **Markdown** (.md)

## Troubleshooting

### "OPENAI_API_KEY not set"
- Ensure `.env` file exists in the project root
- Add your API key to `.env`

### "ModuleNotFoundError"
- Run `pip install -r requirements.txt` again
- Check Python version (3.9+)

### FAISS Not Loading
- Delete `data/vector_store` folder and restart
- Vector store will be recreated on next document upload

## Performance Tips

- Use a smaller embedding model for faster processing
- Adjust `CHUNK_SIZE` based on document complexity
- Use GPU support by changing `device` in `embeddings_manager.py`

## Future Enhancements

- [ ] Multi-document conversation memory
- [ ] Custom prompt templates
- [ ] Document metadata filtering
- [ ] Query expansion/optimization
- [ ] Batch processing
- [ ] Export chat history
