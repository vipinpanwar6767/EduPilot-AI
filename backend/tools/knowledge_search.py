def search_knowledge_base(query: str) -> dict:

    """Search educational documents for course information."""

    if not isinstance(query, str) or not query.strip():
        raise ValueError("Query must be a non-empty string.")

    from rag.retriever import retrieve_documents
    from rag_pipeline import build_context

    results = retrieve_documents(
        query.strip(),
        top_k=1
    )

    context = build_context(results)

    if not context:
        return {
            "found": False,
            "context": ""
        }

    return {
        "found": True,
        "context": context
    }


if __name__ == "__main__":

    query = "Which course teaches SQL?"

    result = search_knowledge_base(query)

    print("Context Found:", result["found"])

    print("\nRetrieved Context:")

    print(result["context"])