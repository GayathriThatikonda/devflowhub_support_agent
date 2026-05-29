from rag_tool import docs_search

result = docs_search.invoke(
    "How do I use Prompt Studio?"
)

print(result)