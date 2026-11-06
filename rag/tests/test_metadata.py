from rag.metadata import create_metadata


def test_pdf_metadata():
    metadata = create_metadata(
        source="test.pdf",
        file_type="pdf",
        page=2
    )

    print("\nPDF Metadata:")
    print(metadata)


def test_docx_metadata():
    metadata = create_metadata(
        source="test.docx",
        file_type="docx",
        paragraph=5,
        section="Company Leave Policy"
    )

    print("\nDOCX Metadata:")
    print(metadata)


def test_txt_metadata():
    metadata = create_metadata(
        source="test.txt",
        file_type="txt",
        line=8
    )

    print("\nTXT Metadata:")
    print(metadata)


if __name__ == "__main__":
    test_pdf_metadata()
    test_docx_metadata()
    test_txt_metadata()
