from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings
import os

# Load embedding model
def get_embedding_model():
    return SentenceTransformerEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )


# Create or load vector DB
def create_vectorstore(documents, persist_directory="chroma_db"):
    """
    Converts documents into embeddings and stores in ChromaDB
    """

    embeddings = get_embedding_model()

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=persist_directory
    )

    vectorstore.persist()

    return vectorstore