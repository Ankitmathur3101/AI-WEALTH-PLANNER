from langchain_community.llms import Ollama

def get_llm():
    """
    Connect to local Llama3.2 model via Ollama
    """

    llm = Ollama(
        model="llama3.2"
    )

    return llm