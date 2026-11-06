function ModelCard({ provider, answer, latency, success, loading }) {
  return (
    <div className="model-card">
      <div className="model-card-header">
        <h2>{provider}</h2>

        {loading ? (
          <span className="status generating">
            Generating...
          </span>
        ) : success ? (
          <span className="status success">
            ✓ Answer
          </span>
        ) : (
          <span className="status error">
            ⚠ Unable to generate response
          </span>
        )}
      </div>

      <div className="model-card-body">
        {loading ? (
          <div className="loading-message">
            Generating response...
          </div>
        ) : success ? (
          <p>{answer}</p>
        ) : (
          <p className="error-message">
            Unable to generate a response from this model.
          </p>
        )}
      </div>

      {!loading && (
        <div className="model-card-footer">
          <span>
            Response time: {latency}s
          </span>
        </div>
      )}
    </div>
  );
}

export default ModelCard;