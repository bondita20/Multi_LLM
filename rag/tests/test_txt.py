from rag.loaders.txt_loader import load_txt


txt_path = "rag/tests/test.txt"

documents = load_txt(txt_path)

print("Total lines extracted:", len(documents))

for document in documents:

    print("\n-------------------------")
    print("Source:", document["metadata"]["source"])
    print("File type:", document["metadata"]["file_type"])
    print("Line:", document["metadata"]["line"])
    print("Text:")
    print(document["text"])
