def chunk_documents(
    documents: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 50
) -> list[dict]:
    """
    Split extracted documents into smaller chunks
    while preserving their metadata.

    Args:
        documents: Documents returned by the ingestion pipeline.
        chunk_size: Maximum number of characters in each chunk.
        chunk_overlap: Number of characters shared between chunks.

    Returns:
        A list of chunks containing text and metadata.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0.")

    if chunk_overlap < 0:
        raise ValueError("chunk_overlap cannot be negative.")

    if chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be smaller than chunk_size."
        )

    chunks = []

    for document in documents:

        text = document["text"]
        metadata = document["metadata"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunk_metadata = metadata.copy()

                chunk_metadata["chunk_index"] = len(chunks)

                chunks.append({
                    "text": chunk_text,
                    "metadata": chunk_metadata
                })

            if end >= len(text):
                break

            start = end - chunk_overlap

    return chunks