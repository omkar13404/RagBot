"""Test script to verify RAG chatbot functionality."""

import os
import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

from src.document_loader import load_and_process_file
from src.vector_store import VectorStoreManager
from src.embeddings_manager import EmbeddingsManager
import config


def test_embeddings():
    """Test embeddings manager."""
    print("🧪 Testing Embeddings Manager...")
    try:
        em = EmbeddingsManager()
        embeddings = em.get_embeddings()
        print("✅ Embeddings manager initialized successfully")
        print(f"   Model: {config.EMBEDDING_MODEL}")
        return True
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


def test_document_loading():
    """Test document loading."""
    print("\n🧪 Testing Document Loading...")
    doc_dir = Path("data/uploaded_documents")
    
    if not doc_dir.exists():
        print(f"❌ Document directory not found: {doc_dir}")
        return False
    
    txt_files = list(doc_dir.glob("*.txt"))
    if not txt_files:
        print("❌ No TXT files found in data/uploaded_documents")
        return False
    
    try:
        test_file = txt_files[0]
        documents = load_and_process_file(str(test_file))
        print(f"✅ Successfully loaded {len(documents)} chunks from {test_file.name}")
        print(f"   First chunk preview: {documents[0].page_content[:100]}...")
        return documents
    except Exception as e:
        print(f"❌ Error loading documents: {e}")
        return False


def test_vector_store(documents):
    """Test vector store."""
    print("\n🧪 Testing Vector Store...")
    try:
        vs_manager = VectorStoreManager()
        
        # Add documents
        if documents:
            print(f"   Adding {len(documents)} documents to vector store...")
            vs_manager.add_documents(documents)
            print("✅ Documents added to vector store successfully")
        
        # Test search
        query = "What is Python?"
        results = vs_manager.search(query, k=2)
        print(f"✅ Search test passed. Found {len(results)} similar documents for: '{query}'")
        if results:
            print(f"   Top result preview: {results[0].page_content[:100]}...")
        
        return True
    except Exception as e:
        print(f"❌ Error with vector store: {e}")
        return False


def test_llm_config():
    """Test LLM configuration."""
    print("\n🧪 Testing LLM Configuration...")
    try:
        provider = config.MODEL_PROVIDER
        if provider == "openai":
            if not config.OPENAI_API_KEY or config.OPENAI_API_KEY.startswith("sk-test"):
                print("⚠️  WARNING: OpenAI API key not configured properly")
                print("   To use OpenAI, update .env with your actual OPENAI_API_KEY")
                return False
        elif provider == "google":
            if not config.GOOGLE_API_KEY:
                print("⚠️  WARNING: Google API key not configured")
                print("   To use Google Gemini, update .env with your GOOGLE_API_KEY")
                return False
        
        print(f"✅ LLM Configuration: {provider.upper()}")
        print(f"   Model: {config.LLM_MODEL}")
        return True
    except Exception as e:
        print(f"❌ Error with LLM config: {e}")
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("🤖 RAG CHATBOT - FUNCTIONALITY TEST")
    print("=" * 60)
    
    tests = [
        ("Embeddings", test_embeddings),
        ("Document Loading", lambda: test_document_loading()),
        ("LLM Config", test_llm_config),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            if name == "Document Loading":
                result = test_func
            else:
                result = test_func()
            results.append((name, bool(result)))
        except Exception as e:
            print(f"❌ Test '{name}' failed: {e}")
            results.append((name, False))
    
    # Test vector store with loaded documents
    docs = test_document_loading()
    if docs:
        vs_result = test_vector_store(docs)
        results.append(("Vector Store", vs_result))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 TEST SUMMARY")
    print("=" * 60)
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")
    
    passed = sum(1 for _, r in results if r)
    total = len(results)
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All core functionality tests passed!")
        print("\n💡 Next steps:")
        print("1. Update .env with your actual API keys")
        print("2. Run: streamlit run app.py")
        print("3. Upload documents and start chatting!")
    else:
        print("\n⚠️  Some tests failed. Check errors above.")


if __name__ == "__main__":
    main()
