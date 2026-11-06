from rag.retrieval.retriever import Retriever
from rag.embeddings.embedder import Embedder
from rag.vector_store.chroma_store import ChromaVectorStore
from rag.context.context_builder import build_context
from rag.output.rag_response import create_rag_response


if __name__ == "__main__":

    question = (
        "How many weeks of maternity leave "
        "do employees get?"
    )

    print("Initializing components...")

    embedder = Embedder()

    vector_store = ChromaVectorStore(
        collection_name="test_rag_documents",
        persist_directory="chroma_data"
    )

    retriever = Retriever(
        embedder=embedder,
        vector_store=vector_store
    )

    # 1. Retrieve relevant chunks
    retrieved_documents = retriever.retrieve(
        query=question,
        top_k=3
    )

    print(
        "Retrieved chunks:",
        len(retrieved_documents)
    )

    # 2. Build context
    context = build_context(
        retrieved_documents
    )

    # 3. Create final RAG response
    rag_response = create_rag_response(
        question=question,
        retrieved_documents=retrieved_documents,
        context=context
    )

    print("\n===================================")
    print("RAG RESPONSE")
    print("===================================")

    print("\nQuestion:")
    print(rag_response["question"])

    print("\nContext:")
    print(rag_response["context"])

    print("\nSources:")

    for source in rag_response["sources"]:
        print(source)