def create_rag_response(
    question: str,
    retrieved_documents: list[dict],
    context: str
) -> dict:
    """
    Create a clean response object for the RAG system.

    This object will later be consumed by
    the Multi-LLM system.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    sources = []

    for document in retrieved_documents:

        metadata = document.get("metadata", {})

        source = {
            "source": metadata.get("source"),
            "file_type": metadata.get("file_type"),
            "page": metadata.get("page"),
            "paragraph": metadata.get("paragraph"),
            "section": metadata.get("section"),
            "line": metadata.get("line"),
            "chunk_index": metadata.get("chunk_index"),
            "distance": document.get("distance")
        }

        # Remove fields that do not have a value
        source = {
            key: value
            for key, value in source.items()
            if value is not None
        }

        sources.append(source)

    return {
        "question": question,
        "context": context,
        "sources": sources
    }