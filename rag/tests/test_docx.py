from rag.loaders.docx_loader import load_docx


docx_path = "rag/tests/test.docx"

documents = load_docx(docx_path)

print("Total paragraphs extracted:", len(documents))

for document in documents:
    print("\n-------------------------")
    print("Source:", document["metadata"]["source"])
    print("File type:", document["metadata"]["file_type"])
    print("Paragraph:", document["metadata"]["paragraph"])
    print("Section:", document["metadata"]["section"])
    print("Text:")
    print(document["text"])
