import chromadb


class ChromaVectorStore:
    """
    Local ChromaDB vector store for storing
    document chunks, embeddings, and metadata.
    """

    def __init__(
        self,
        collection_name: str = "rag_documents",
        persist_directory: str = "chroma_data"
    ):
        self.client = chromadb.PersistentClient(
            path=persist_directory
        )

        self.collection = self.client.get_or_create_collection(
            name=collection_name
        )

    def add_documents(
        self,
        documents: list[dict]
    ) -> None:
        """
        Store embedded document chunks in ChromaDB.
        """

        if not documents:
            return

        ids = []
        texts = []
        embeddings = []
        metadatas = []

        for index, document in enumerate(documents):

            metadata = document["metadata"]

            document_id = (
                f"{metadata['source']}_"
                f"{metadata.get('chunk_index', index)}"
            )

            ids.append(document_id)
            texts.append(document["text"])
            embeddings.append(document["embedding"])

            # Chroma metadata values must be simple scalar values.
            clean_metadata = {
                key: value
                for key, value in metadata.items()
                if value is not None
            }

            metadatas.append(clean_metadata)

        self.collection.upsert(
            ids=ids,
            documents=texts,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5
    ) -> dict:
        """
        Search the vector store for the most relevant chunks.
        """

        if not query_embedding:
            raise ValueError("Query embedding cannot be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be greater than 0.")

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k
        )

        return results