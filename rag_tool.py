from langchain.tools import tool
@tool
def docs_search(query: str) -> str:
    """
    Searches DevFlowHub documentation.
    """

    docs = {
        "prompt studio":
        "Prompt Studio supports A/B testing and prompt evaluation.",

        "deployment":
        "Go to Deploy → Production to deploy pipelines.",

        "rag":
        "RAG combines retrieval with LLM generation.",

        "fine tuning":
        "Fine-tuning improves task-specific consistency."
    }

    query = query.lower()

    for key, value in docs.items():
        if key in query:
            return value

    return "No matching documentation found."