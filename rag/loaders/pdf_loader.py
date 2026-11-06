from pathlib import Path
from pypdf import PdfReader

from rag.metadata import create_metadata


def load_pdf(file_path: str) -> list[dict]:
    """
    Extract text from a PDF page by page.
    Page numbers are preserved for citations.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("The provided file is not a PDF.")

    reader = PdfReader(file_path)

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""
        text = text.strip()

        if not text:
            continue

        documents.append({
            "text": text,
            "metadata": create_metadata(
                source=path.name,
                file_type="pdf",
                page=page_number
            )
        })

    return documents