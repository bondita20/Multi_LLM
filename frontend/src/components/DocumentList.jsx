function DocumentList({
  documents = [],
  selectedDocument,
  onSelectDocument,
}) {
  // Temporary demo data.
  // This will be replaced automatically when real backend
  // documents are available.
  const demoDocuments = [
    {
      id: "demo-1",
      name: "Employee_Handbook.pdf",
      status: "Ready",
      type: "PDF",
    },
    {
      id: "demo-2",
      name: "Company_Policy.docx",
      status: "Ready",
      type: "DOCX",
    },
    {
      id: "demo-3",
      name: "Project_Requirements.txt",
      status: "Ready",
      type: "TXT",
    },
  ];

  const displayedDocuments =
    documents.length > 0 ? documents : demoDocuments;

  const isSelected = (document) => {
    if (!selectedDocument) return false;

    return (
      selectedDocument.id === document.id ||
      selectedDocument === document.id
    );
  };

  return (
    <section className="document-list-section">
      <div className="document-list-header">
        <div>
          <h3>Your Documents</h3>
          <p>
            Select a document to ask questions about its content.
          </p>
        </div>

        <span className="document-count">
          {displayedDocuments.length}
        </span>
      </div>

      <div className="document-list">
        {displayedDocuments.map((document) => (
          <button
            type="button"
            key={document.id}
            className={`document-item ${
              isSelected(document) ? "selected" : ""
            }`}
            onClick={() => onSelectDocument(document)}
          >
            <div className="document-icon">
              {document.type === "DOCX"
                ? "W"
                : document.type === "TXT"
                ? "T"
                : "P"}
            </div>

            <div className="document-info">
              <strong>{document.name}</strong>

              <div className="document-meta">
                <span>{document.type}</span>
                <span>•</span>
                <span className="document-status">
                  <span className="status-dot"></span>
                  {document.status || "Ready"}
                </span>
              </div>
            </div>

            {isSelected(document) && (
              <span className="document-selected-icon">
                ✓
              </span>
            )}
          </button>
        ))}
      </div>
    </section>
  );
}

export default DocumentList;