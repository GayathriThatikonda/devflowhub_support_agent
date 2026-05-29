from dotenv import load_dotenv

load_dotenv()

from tools import (
    calculate_pipeline_cost,
    pipeline_diagnostics,
    model_recommender,
    usage_stats
)

from rag_tool import docs_search


while True:

    query = input("\nUser: ")

    if query.lower() == "exit":
        break

    query_lower = query.lower()

    if "cost" in query_lower:

        print(
            "\nAgent:",
            calculate_pipeline_cost.invoke("pipe_xyz")
        )

    elif "broken" in query_lower:

        print(
            "\nAgent:",
            pipeline_diagnostics.invoke("pipe_xyz")
        )

    elif "model" in query_lower:

        print(
            "\nAgent:",
            model_recommender.invoke("summarization")
        )

    elif "usage" in query_lower:

        print(
            "\nAgent:",
            usage_stats.invoke("Gayathri")
        )

    elif (
        "prompt studio" in query_lower
        or "rag" in query_lower
        or "deployment" in query_lower
    ):

        print(
            "\nAgent:",
            docs_search.invoke(query)
        )

    else:

        print("\nAgent: Mock response")