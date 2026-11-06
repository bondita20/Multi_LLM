function DocumentAnswer({ answer, loading }) {
  if (loading) {
    return (
      <section className="document-answer-section">
        <div className="answer-header">
          <h2>Document Answer</h2>
        </div>

        <div className="answer-loading">
          <div className="loading-spinner"></div>

          <div>
            <strong>Searching document...</strong>
            <span>
              Finding the most relevant information
            </span>
          </div>
        </div>
      </section>
    );
  }

  if (!answer) {
    return null;
  }

  return (
    <section className="document-answer-section">
      <div className="answer-header">
        <h2>Document Answer</h2>

        <span className="answer-badge">
          Based on document
        </span>
      </div>

      <div className="answer-content">
        {answer}
      </div>
    </section>
  );
}

export default DocumentAnswer;