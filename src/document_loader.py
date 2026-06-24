"""Document loading and processing utilities."""

from pathlib import Path
from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import config


def load_pdf(file_path: str) -> List[Document]:
    """Load PDF file and return documents."""
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents


def load_text_file(file_path: str) -> List[Document]:
    """Load text file and return documents."""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    return [Document(page_content=content, metadata={"source": file_path})]


def split_documents(documents: List[Document]) -> List[Document]:
    """Split documents into chunks."""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.CHUNK_SIZE,
        chunk_overlap=config.CHUNK_OVERLAP,
    )
    return text_splitter.split_documents(documents)


def load_and_process_file(file_path: str) -> List[Document]:
    """Load and process a file (PDF or text)."""
    file_ext = Path(file_path).suffix.lower()
    
    if file_ext == ".pdf":
        documents = load_pdf(file_path)
    elif file_ext in [".txt", ".md"]:
        documents = load_text_file(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_ext}")
    
    processed_docs = split_documents(documents)
    return processed_docs
