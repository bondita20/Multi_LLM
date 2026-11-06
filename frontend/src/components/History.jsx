function History({
  history,
  onSelect,
  onClear,
  onClose,
}) {
  return (
    <div className="history-overlay">
      <div className="history-panel">

        {/* HEADER */}
        <div className="history-header">
          <div>
            <h2>History</h2>
            <p>Your previous questions and responses</p>
          </div>

          <button
            type="button"
            className="history-close-button"
            onClick={onClose}
            title="Close history"
          >
            ×
          </button>
        </div>

        {/* HISTORY LIST */}
        <div className="history-list">

          {history.length === 0 ? (
            <div className="history-empty">
              <div className="history-empty-icon">
                ◷
              </div>

              <h3>No history yet</h3>

              <p>
                Your previous questions will appear here.
              </p>
            </div>
          ) : (
            history.map((item) => (
              <button
                type="button"
                className="history-item"
                key={item.id}
                onClick={() => onSelect(item)}
              >

                <div className="history-item-icon">
                  {item.type === "document" ? "📄" : "◷"}
                </div>

                <div className="history-item-content">

                  <div className="history-item-question">
                    {item.question}
                  </div>

                  <div className="history-item-meta">
                    <span>
                      {item.type === "document"
                        ? "Document"
                        : "Multi-LLM"}
                    </span>

                    <span>•</span>

                    <span>
                      {new Date(item.createdAt).toLocaleString()}
                    </span>
                  </div>

                  {item.documentName && (
                    <div className="history-document-name">
                      📄 {item.documentName}
                    </div>
                  )}

                </div>

                <div className="history-arrow">
                  →
                </div>

              </button>
            ))
          )}

        </div>

        {/* FOOTER */}
        {history.length > 0 && (
          <div className="history-footer">

            <button
              type="button"
              className="clear-history-button"
              onClick={onClear}
            >
              Clear History
            </button>

          </div>
        )}

      </div>
    </div>
  );
}

export default History;