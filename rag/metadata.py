from typing import Optional


def create_metadata(
    source: str,
    file_type: str,
    page: Optional[int] = None,
    paragraph: Optional[int] = None,
    section: Optional[str] = None,
    line: Optional[int] = None,
) -> dict:
    """
    Create a common metadata structure for all supported
    document types.
    """

    return {
        "source": source,
        "file_type": file_type,
        "page": page,
        "paragraph": paragraph,
        "section": section,
        "line": line,
    }