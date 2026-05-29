from tools import (
    calculate_pipeline_cost,
    pipeline_diagnostics,
    model_recommender,
    usage_stats
)

print(
    calculate_pipeline_cost.invoke("pipe_xyz")
)

print(
    pipeline_diagnostics.invoke("pipe_xyz")
)

print(
    model_recommender.invoke("summarization")
)

print(
    usage_stats.invoke("Gayathri")
)