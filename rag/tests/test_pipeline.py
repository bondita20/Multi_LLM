from pathlib import Path

import pytest

from rag.pipeline import process_document


TEST_FILES = [
    Path("rag/tests/test.pdf"),
    Path("rag/tests/test.docx"),
    Path("rag/tests/test.txt"),
]


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_document(file_path):
    documents = process_document(str(file_path))

    assert documents
    assert len(documents) > 0

    for document in documents:
        assert "text" in document
        assert "metadata" in document
        assert document["text"]
        assert document["metadata"]