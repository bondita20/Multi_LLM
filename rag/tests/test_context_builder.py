from rag.context.context_builder import build_context


retrieved_documents = [
    {
        "text": (
            "Employees are entitled to 26 weeks "
            "of maternity leave according to the "
            "company leave policy."
        ),
        "metadata": {
            "source": "test.pdf",
            "file_type": "pdf",
            "page": 2,
            "chunk_index": 0
        },
        "distance": 0.15,
        "id": "test.pdf_0"
    },
    {
        "text": (
            "Employees should submit the required "
            "leave application before beginning "
            "their leave."
        ),
        "metadata": {
            "source": "test.pdf",
            "file_type": "pdf",
            "page": 2,
            "chunk_index": 1
        },
        "distance": 0.21,
        "id": "test.pdf_1"
    },
    {
        "text": (
            "The standard working hours are from "
            "9:00 AM to 6:00 PM."
        ),
        "metadata": {
            "source": "test.docx",
            "file_type": "docx",
            "section": "Working Hours",
            "paragraph": 3,
            "chunk_index": 2
        },
        "distance": 0.35,
        "id": "test.docx_2"
    }
]


context = build_context(
    retrieved_documents
)


print("Generated Context")
print("=================")
print(context)