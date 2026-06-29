from langchain_community.document_loaders import PyPDFLoader, TextLoader
import os

def load_pdf(file_path):
    """
    Load PDF file and extract text
    """
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents


def load_txt(file_path):
    """
    Load TXT file and extract text
    """
    loader = TextLoader(file_path)
    documents = loader.load()
    return documents


def load_document(file_path):
    """
    Automatically detect file type and load accordingly
    """
    if file_path.endswith(".pdf"):
        return load_pdf(file_path)
    elif file_path.endswith(".txt"):
        return load_txt(file_path)
    else:
        raise ValueError("Unsupported file type. Only PDF and TXT allowed.")