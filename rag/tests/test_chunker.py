from rag.chunking.chunker import chunk_documents


documents = [
    {
        "text": (
            "Employees are entitled to 26 weeks of maternity leave "
            "according to the company leave policy. "
            "Employees should submit the required leave application "
            "before beginning their leave."
        ),
        "metadata": {
            "source": "test.pdf",
            "file_type": "pdf",
            "page": 2,
            "paragraph": None,
            "section": None,
            "line": None
        }
    }
]


chunks = chunk_documents(
    documents,
    chunk_size=100,
    chunk_overlap=20
)


print("Total chunks:", len(chunks))

for chunk in chunks:

    print("\n-------------------------")

    print("Chunk index:")
    print(chunk["metadata"]["chunk_index"])

    print("\nText:")
    print(chunk["text"])

    print("\nMetadata:")
    print(chunk["metadata"])