from pathlib import Path
from docx import Document

from rag.metadata import create_metadata


def load_docx(file_path: str) -> list[dict]:
    """
    Extract text from a DOCX document while preserving
    paragraph and section information.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".docx":
        raise ValueError("The provided file is not a DOCX file.")

    document = Document(file_path)

    documents = []

    current_section = None

    for paragraph_number, paragraph in enumerate(
        document.paragraphs,
        start=1
    ):

        text = paragraph.text.strip()

        if not text:
            continue

        if paragraph.style and paragraph.style.name.startswith("Heading"):
            current_section = text

        documents.append({
            "text": text,
            "metadata": create_metadata(
                source=path.name,
                file_type="docx",
                paragraph=paragraph_number,
                section=current_section
            )
        })

    return documents