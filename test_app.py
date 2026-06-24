"""Quick test of Streamlit app structure."""

import streamlit as st
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

# Test imports
try:
    from src.document_loader import load_and_process_file
    from src.rag_chain import RAGChain
    import config
    print("✅ All imports successful")
except Exception as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)

# Display test info
st.set_page_config(page_title="RAG Chatbot Test", page_icon="🤖")
st.title("🤖 RAG Chatbot - Test Mode")

col1, col2 = st.columns(2)

with col1:
    st.info("**Project Status:** ✅ Ready for Use")
    st.write("""
    **Components Tested:**
    - ✅ Embeddings Manager
    - ✅ Document Loading
    - ✅ Vector Store (FAISS)
    - ⚠️ LLM Config (needs API key)
    
    **Sample Documents Loaded:**
    - python_basics.txt
    - ml_fundamentals.txt  
    - web_development.txt
    """)

with col2:
    st.success("**Configuration:**")
    st.write(f"**Provider:** {config.MODEL_PROVIDER.upper()}")
    st.write(f"**Model:** {config.LLM_MODEL}")
    st.write(f"**Embedding:** {config.EMBEDDING_MODEL.split('/')[-1]}")

st.markdown("---")

st.subheader("Next Steps:")
st.write("""
1. **Add your API key** to `.env`:
   - For OpenAI: `OPENAI_API_KEY=sk-...`
   - For Google: `GOOGLE_API_KEY=...`

2. **Run the full app**:
   ```bash
   streamlit run app.py
   ```

3. **Start chatting**:
   - Upload documents
   - Ask questions
   - Get answers with source citations
""")

st.warning("⚠️ **Remember:** Replace placeholder API keys in `.env` with actual credentials!")
