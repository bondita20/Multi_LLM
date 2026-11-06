from sentence_transformers import SentenceTransformer


class Embedder:
    """
    Generates vector embeddings for text using
    a local Sentence Transformer model.
    """

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2"
    ):
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str) -> list[float]:
        """
        Generate an embedding for a single text.
        """

        if not text or not text.strip():
            raise ValueError("Text cannot be empty.")

        embedding = self.model.encode(text)

        return embedding.tolist()

    def embed_documents(
        self,
        documents: list[dict]
    ) -> list[dict]:
        """
        Generate embeddings for document chunks
        while preserving their text and metadata.
        """

        if not documents:
            return []

        texts = [document["text"] for document in documents]

        embeddings = self.model.encode(texts)

        results = []

        for document, embedding in zip(
            documents,
            embeddings
        ):
            results.append({
                "text": document["text"],
                "metadata": document["metadata"].copy(),
                "embedding": embedding.tolist()
            })

        return results