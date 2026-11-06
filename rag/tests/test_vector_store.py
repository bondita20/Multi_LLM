from rag.pipeline import process_document
from rag.chunking.chunker import chunk_documents
from rag.embeddings.embedder import Embedder
from rag.vector_store.chroma_store import ChromaVectorStore


def prepare_document(
    file_path: str,
    embedder: Embedder
):
    """
    Load → chunk → embed a document.
    """

    documents = process_document(file_path)

    chunks = chunk_documents(
        documents,
        chunk_size=100,
        chunk_overlap=20
    )

    embedded_chunks = embedder.embed_documents(chunks)

    return embedded_chunks


if __name__ == "__main__":

    print("Initializing embedding model...")

    embedder = Embedder()

    print("Initializing vector store...")

    vector_store = ChromaVectorStore(
        collection_name="test_rag_documents",
        persist_directory="chroma_data"
    )

    all_documents = []

    files = [
        "rag/tests/test.pdf",
        "rag/tests/test.docx",
        "rag/tests/test.txt"
    ]

    for file_path in files:

        print("\nProcessing:", file_path)

        embedded_chunks = prepare_document(
            file_path,
            embedder
        )

        print(
            "Embedded chunks:",
            len(embedded_chunks)
        )

        all_documents.extend(embedded_chunks)

    print("\nTotal chunks:", len(all_documents))

    print("\nStoring documents in ChromaDB...")

    vector_store.add_documents(all_documents)

    print("Documents stored successfully.")

    print(
        "\nTotal records in collection:",
        vector_store.collection.count()
    )