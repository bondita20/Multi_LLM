from rag.loaders.pdf_loader import load_pdf

pdf_path = "rag/tests/test.pdf"

documents = load_pdf(pdf_path)

print("Total pages extracted:", len(documents))

for document in documents:
    print("\n-------------------------")
    print("Source:", document["metadata"]["source"])
    print("Page:", document["metadata"]["page"])
    print("Text:")
    print(document["text"][:300])
