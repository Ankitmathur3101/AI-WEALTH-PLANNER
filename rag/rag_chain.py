from rag.retriever import get_retriever
from rag.llm import get_llm


def get_answer(question):
    """
    Full RAG pipeline:
    1. Retrieve relevant chunks
    2. Send to LLM
    3. Return answer
    """

    retriever = get_retriever()
    llm = get_llm()

    # Step 1: Get relevant documents
    docs = retriever.get_relevant_documents(question)

    context = "\n\n".join([doc.page_content for doc in docs])

    # Step 2: Prompt for LLM
    prompt = f"""
You are a financial advisor AI for Indian investors.

Use the context below to answer the question.

Context:
{context}

Question:
{question}

Give a clear, simple, and practical answer.
"""

    # Step 3: Get response from LLM
    response = llm.invoke(prompt)

    return response, docs