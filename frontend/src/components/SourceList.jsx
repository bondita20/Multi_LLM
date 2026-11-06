function SourceList({ sources }) {
  if (!sources || sources.length === 0) {
    return null;
  }

  return (
    <section className="sources-section">
      <div className="sources-header">
        <div className="sources-title">
          <span className="sources-title-icon">⌕</span>

          <div>
            <h2>Sources & Citations</h2>
            <span>
              Information retrieved from your document
            </span>
          </div>
        </div>

        <span className="sources-count">
          {sources.length}{" "}
          {sources.length === 1 ? "source" : "sources"}
        </span>
      </div>

      <div className="sources-container">
        {sources.map((source, index) => (
          <div
            className="source-card"
            key={source.chunk_id || index}
          >
            <div className="source-card-header">
              <div className="source-file">
                <span className="source-icon">📄</span>

                <div className="source-file-info">
                  <strong>{source.filename}</strong>

                  {source.page && (
                    <span>Page {source.page}</span>
                  )}
                </div>
              </div>

              {typeof source.score === "number" && (
                <span className="source-score">
                  {Math.round(source.score * 100)}% relevant
                </span>
              )}
            </div>

            <div className="source-text">
              {source.text}
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}

export default SourceList;