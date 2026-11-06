function DocumentQuestion({
  selectedDocument,
  question,
  setQuestion,
  onAskQuestion,
  loading,
}) {
  if (!selectedDocument) {
    return null;
  }

  return (
    <section className="document-question-section">
      <div className="selected-document-header">
        <div className="selected-document-icon">
          📄
        </div>

        <div>
          <span className="selected-document-label">
            Selected document
          </span>

          <strong>{selectedDocument.filename}</strong>
        </div>
      </div>

      <div className="document-question-input">
        <textarea
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
          placeholder="Ask a question about this document..."
          rows={3}
          disabled={loading}
        />

        <button
          type="button"
          onClick={onAskQuestion}
          disabled={!question.trim() || loading}
        >
          {loading ? "Searching..." : "Ask Question"}
        </button>
      </div>
    </section>
  );
}

export default DocumentQuestion;