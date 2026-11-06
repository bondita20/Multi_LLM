from pathlib import Path

import pytest

from rag.pipeline import process_document
from rag.chunking.chunker import chunk_documents
from rag.embeddings.embedder import Embedder


TEST_FILES = [
    Path("rag/tests/test.pdf"),
    Path("rag/tests/test.docx"),
    Path("rag/tests/test.txt"),
]


@pytest.fixture(scope="module")
def embedder():
    return Embedder()


@pytest.mark.parametrize("file_path", TEST_FILES)
def test_document_embeddings(file_path, embedder):
    # 1. Extract document
    documents = process_document(str(file_path))

    assert documents

    # 2. Create chunks
    chunks = chunk_documents(
        documents,
        chunk_size=100,
        chunk_overlap=20,
    )

    assert chunks

    # 3. Generate embeddings
    embedded_chunks = embedder.embed_documents(chunks)

    assert embedded_chunks
    assert len(embedded_chunks) == len(chunks)

    for chunk in embedded_chunks:
        assert "text" in chunk
        assert "metadata" in chunk
        assert "embedding" in chunk
        assert chunk["embedding"]
        assert len(chunk["embedding"]) > 0