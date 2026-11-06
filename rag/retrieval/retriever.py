from rag.embeddings.embedder import Embedder
from rag.vector_store.chroma_store import ChromaVectorStore


class Retriever:
    """
    Retrieves the most relevant document chunks
    for a user question.
    """

    def __init__(
        self,
        embedder: Embedder,
        vector_store: ChromaVectorStore
    ):
        self.embedder = embedder
        self.vector_store = vector_store

    def retrieve(
        self,
        query: str,
        top_k: int = 5
    ) -> list[dict]:
        """
        Retrieve the most relevant chunks for a query.
        """

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        # Convert user question into an embedding
        query_embedding = self.embedder.embed_text(query)

        # Search ChromaDB
        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        retrieved_documents = []

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]
        ids = results.get("ids", [[]])[0]

        for document, metadata, distance, document_id in zip(
            documents,
            metadatas,
            distances,
            ids
        ):
            retrieved_documents.append({
                "text": document,
                "metadata": metadata,
                "distance": distance,
                "id": document_id
            })

        return retrieved_documents