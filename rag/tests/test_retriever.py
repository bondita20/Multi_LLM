from rag.embeddings.embedder import Embedder
from rag.vector_store.chroma_store import ChromaVectorStore
from rag.retrieval.retriever import Retriever


if __name__ == "__main__":

    print("Initializing embedding model...")

    embedder = Embedder()

    print("Connecting to vector store...")

    vector_store = ChromaVectorStore(
        collection_name="test_rag_documents",
        persist_directory="chroma_data"
    )

    retriever = Retriever(
        embedder=embedder,
        vector_store=vector_store
    )

    questions = [
        "How many weeks of maternity leave do employees get?",
        "What are the standard working hours?",
        "Can employees work remotely?"
    ]

    for question in questions:

        print("\n===================================")
        print("Question:", question)
        print("===================================")

        results = retriever.retrieve(
            query=question,
            top_k=3
        )

        for index, result in enumerate(results, start=1):

            print("\n-------------------------")
            print("Result:", index)

            print("Text:")
            print(result["text"])

            print("\nMetadata:")
            print(result["metadata"])

            print("\nDistance:")
            print(result["distance"])