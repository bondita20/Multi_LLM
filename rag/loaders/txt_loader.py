from pathlib import Path

from rag.metadata import create_metadata


def load_txt(file_path: str) -> list[dict]:
    """
    Extract text from a TXT file line by line.
    Line numbers are preserved for citations.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".txt":
        raise ValueError("The provided file is not a TXT file.")

    documents = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            text = line.strip()

            if not text:
                continue

            documents.append({
                "text": text,
                "metadata": create_metadata(
                    source=path.name,
                    file_type="txt",
                    line=line_number
                )
            })

    return documents