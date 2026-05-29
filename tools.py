from langchain.tools import tool


@tool
def calculate_pipeline_cost(pipeline_name: str) -> str:
    """
    Returns estimated pipeline cost.
    """

    mock_costs = {
        "pipe_alpha": "$12",
        "pipe_beta": "$30",
        "pipe_xyz": "$55"
    }

    return mock_costs.get(
        pipeline_name,
        "Pipeline not found"
    )


@tool
def pipeline_diagnostics(pipeline_name: str) -> str:
    """
    Diagnoses pipeline issues.
    """

    if pipeline_name == "pipe_xyz":
        return (
            "Pipeline pipe_xyz failed due to timeout. "
            "Suggested action: restart pipeline."
        )

    return "Pipeline operational."


@tool
def model_recommender(task: str) -> str:
    """
    Recommends best model for a task.
    """

    task = task.lower()

    if "summarization" in task:
        return "Recommended model: GPT-4o-mini"

    if "coding" in task:
        return "Recommended model: GPT-4.1"

    if "chatbot" in task:
        return "Recommended model: GPT-4o"

    return "Recommended model: GPT-4o-mini"
@tool
def usage_stats(user: str) -> str:
    """
    Returns mock usage statistics.
    """

    return (
        f"{user} used 125K tokens "
        "across 42 pipeline runs this month."
    )