import { useState } from "react";

function DocumentUpload({ onFileSelect }) {
  const [selectedFile, setSelectedFile] = useState(null);

  const handleFileChange = (event) => {
    const file = event.target.files[0];

    if (!file) {
      return;
    }

    const allowedTypes = [
      "application/pdf",
      "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
      "text/plain",
    ];

    if (!allowedTypes.includes(file.type)) {
      alert("Please select a PDF, DOCX, or TXT file.");
      event.target.value = "";
      return;
    }

    setSelectedFile(file);
    onFileSelect(file);
  };

  const formatFileSize = (bytes) => {
    if (bytes < 1024 * 1024) {
      return `${(bytes / 1024).toFixed(1)} KB`;
    }

    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  };

  return (
    <section className="document-upload">
      <div className="upload-icon">📄</div>

      <h2>Upload Document</h2>

      <p>
        Upload a PDF, DOCX, or TXT file to start asking questions.
      </p>

      {selectedFile && (
        <div className="selected-file">
          <div className="selected-file-icon">📄</div>

          <div className="selected-file-info">
            <strong>{selectedFile.name}</strong>

            <span>
              {selectedFile.type === "application/pdf"
                ? "PDF"
                : selectedFile.type ===
                  "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                ? "DOCX"
                : "TXT"}{" "}
              • {formatFileSize(selectedFile.size)}
            </span>
          </div>
        </div>
      )}

      <label className="upload-button">
        {selectedFile ? "Choose Another File" : "Choose File"}

        <input
          type="file"
          accept=".pdf,.docx,.txt"
          onChange={handleFileChange}
          hidden
        />
      </label>
    </section>
  );
}

export default DocumentUpload;