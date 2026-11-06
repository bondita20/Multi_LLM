from pathlib import Path

from rag.loaders.pdf_loader import load_pdf
from rag.loaders.docx_loader import load_docx
from rag.loaders.txt_loader import load_txt


SUPPORTED_FILE_TYPES = {
    ".pdf": load_pdf,
    ".docx": load_docx,
    ".txt": load_txt,
}


def process_document(file_path: str) -> list[dict]:
    """
    Process a document using the appropriate loader.

    Supported formats:
        PDF, DOCX, TXT

    Returns:
        A list of extracted documents containing text and metadata.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    file_extension = path.suffix.lower()

    if file_extension not in SUPPORTED_FILE_TYPES:
        supported = ", ".join(SUPPORTED_FILE_TYPES.keys())
        raise ValueError(
            f"Unsupported file type: {file_extension}. "
            f"Supported types are: {supported}"
        )

    loader = SUPPORTED_FILE_TYPES[file_extension]

    return loader(file_path)