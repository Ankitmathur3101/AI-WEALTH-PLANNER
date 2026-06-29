from langchain_community.vectorstores import Chroma
from rag.vectorstore import get_embedding_model


def get_retriever(persist_directory="chroma_db"):
    """
    Load ChromaDB and return retriever
    """

    embeddings = get_embedding_model()

    vectorstore = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever