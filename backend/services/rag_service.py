from rag.chunking.chunker import chunk_documents
from rag.context.context_builder import build_context
from rag.embeddings.embedder import Embedder
from rag.output.rag_response import create_rag_response
from rag.pipeline import process_document
from rag.retrieval.retriever import Retriever
from rag.vector_store.chroma_store import ChromaVectorStore


class RAGService:
    """
    Service layer responsible for coordinating the complete RAG workflow.
    """

    def __init__(
        self,
        collection_name: str = "enterprise_rag_documents",
        persist_directory: str = "chroma_data",
    ):
        self.embedder = Embedder()

        self.vector_store = ChromaVectorStore(
            collection_name=collection_name,
            persist_directory=persist_directory,
        )

        self.retriever = Retriever(
            embedder=self.embedder,
            vector_store=self.vector_store,
        )

    def ingest_document(self, file_path: str, source_name: str) -> dict:
        """
        Extract, chunk, embed, and store a document.
        """

        documents = process_document(file_path)

        for document in documents:
            document["metadata"]["source"] = source_name

        chunks = chunk_documents(
            documents,
            chunk_size=500,
            chunk_overlap=50,
        )

        embedded_chunks = self.embedder.embed_documents(chunks)

        self.vector_store.add_documents(embedded_chunks)

        return {
            "source": source_name,
            "document_count": len(documents),
            "chunk_count": len(embedded_chunks),
        }

    def query(self, question: str, top_k: int = 5) -> dict:
        """
        Retrieve relevant document chunks and build citation-aware context.
        """

        retrieved_documents = self.retriever.retrieve(
            query=question,
            top_k=top_k,
        )

        context = build_context(retrieved_documents)

        return create_rag_response(
            question=question,
            retrieved_documents=retrieved_documents,
            context=context,
        )