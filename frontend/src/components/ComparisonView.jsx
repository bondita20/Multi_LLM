import ModelCard from "./ModelCard";

function ComparisonView({ responses }) {
  if (!responses || responses.length === 0) {
    return null;
  }

  return (
    <section className="comparison-section">
      <h2>Model Responses</h2>

      <div className="comparison-grid">
        {responses.map((response) => (
          <ModelCard
            key={response.provider}
            provider={response.provider}
            answer={response.answer}
            latency={response.latency}
            success={response.success}
            loading={response.loading}
          />
        ))}
      </div>
    </section>
  );
}

export default ComparisonView;