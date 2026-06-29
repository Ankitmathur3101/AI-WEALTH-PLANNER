from langchain.text_splitter import RecursiveCharacterTextSplitter

def split_documents(documents):
    """
    Split large documents into smaller chunks for AI processing
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_documents(documents)

    return chunks