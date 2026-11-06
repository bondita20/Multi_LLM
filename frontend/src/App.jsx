import { useRef, useState } from "react";
import QuestionInput from "./components/QuestionInput";
import ComparisonView from "./components/ComparisonView";
import SourceList from "./components/SourceList";
import History from "./components/History";

import {
  compareModels,
  uploadDocument,
  answerDocumentQuestion,
} from "./services/api";

import "./App.css";

function App() {
  // =========================================
  // DAY 1 — MULTI-LLM STATE
  // =========================================

  const [question, setQuestion] = useState("");
  const [submittedQuestion, setSubmittedQuestion] =
    useState("");
  const [responses, setResponses] = useState([]);
  const [, setLoading] = useState(false);
  const [conversationId, setConversationId] = useState(null);

// =========================================
// HISTORY STATE
// =========================================

const [history, setHistory] = useState(() => {
  try {
    const savedHistory =
      localStorage.getItem("multi_llm_history");

    return savedHistory
      ? JSON.parse(savedHistory)
      : [];
  } catch (error) {
    console.error(
      "Failed to load history:",
      error
    );

    return [];
  }
});

const [showHistory, setShowHistory] =
  useState(false);

  // =========================================
// SAVE TO HISTORY
// =========================================

const saveToHistory = ({
  question,
  responses,
  type = "normal",
  document = null,
  sources = [],
  conversationId = null,
}) => {
  const historyItem = {
    id: `${Date.now()}-${Math.random()}`,
    conversationId,
    question,

    responses: responses.map((response) => ({
      provider: response.provider,
      answer: response.answer,
      latency: response.latency,
      success: response.success,
      loading: false,
    })),

    type,

    documentName:
      document?.name || null,

    document:
      document || null,

    sources:
      sources || [],

    createdAt:
      new Date().toISOString(),
  };

  setHistory((previousHistory) => {
    const updatedHistory = [
      historyItem,
      ...previousHistory,
    ].slice(0, 50);

    localStorage.setItem(
      "multi_llm_history",
      JSON.stringify(updatedHistory)
    );

    return updatedHistory;
  });
};


// =========================================
// CLEAR HISTORY
// =========================================

const handleClearHistory = () => {
  localStorage.removeItem(
    "multi_llm_history"
  );

  setHistory([]);
};


// =========================================
// RESTORE HISTORY ITEM
// =========================================

const handleHistorySelect = (item) => {
  setSubmittedQuestion(item.question);

  setQuestion("");

  setResponses(item.responses || []);
  setConversationId(item.conversationId || null);

  // ---------------------------------------
  // NORMAL QUESTION
  // ---------------------------------------

  if (item.type === "normal") {
    setSelectedDocument(null);
    setAttachedDocument(null);

    setRagResults([]);
    setRagError("");
    setUploadStatus("idle");
  }

  // ---------------------------------------
  // DOCUMENT QUESTION
  // ---------------------------------------

  if (item.type === "document") {
    setSelectedDocument(
      item.document || null
    );

    setAttachedDocument(
      item.document || null
    );

    setRagResults(
      item.sources || []
    );

    setRagError("");

    setUploadStatus(
      item.document
        ? "ready"
        : "idle"
    );
  }

  setShowHistory(false);
};

  // =========================================
  // DAY 2 — FILE / ATTACHMENT STATE
  // =========================================

  const [showAttachmentMenu, setShowAttachmentMenu] =
    useState(false);

  const [selectedFiles, setSelectedFiles] =
    useState([]);

  const [uploadStatus, setUploadStatus] =
    useState("idle");

  const fileInputRef = useRef(null);


  // =========================================
  // DAY 2 — DOCUMENT STATE
  // =========================================

  const [selectedDocument, setSelectedDocument] =
    useState(null);

  const [attachedDocument, setAttachedDocument] =
    useState(null);

  const [ragResults, setRagResults] =
    useState([]);

  const [ragLoading, setRagLoading] =
    useState(false);

  const [ragError, setRagError] =
    useState("");


  // =========================================
  // ATTACHMENT MENU
  // =========================================

  const handleAttachmentClick = () => {
    setShowAttachmentMenu(
      (previous) => !previous
    );
  };


  // =========================================
  // OPEN FILE PICKER
  // =========================================

  const handleUploadFilesClick = () => {
    fileInputRef.current?.click();

    setShowAttachmentMenu(false);
  };


  // =========================================
  // SELECT FILES
  // =========================================

  const handleFilesSelected = (event) => {
    const files = Array.from(
      event.target.files || []
    );

    if (files.length === 0) {
      return;
    }

    const allowedFiles = files.filter((file) => {
      const extension = file.name
        .split(".")
        .pop()
        .toLowerCase();

      return [
        "pdf",
        "docx",
        "txt",
      ].includes(extension);
    });

    if (allowedFiles.length === 0) {
      setUploadStatus("error");

      event.target.value = "";

      return;
    }

    setSelectedFiles(
      (previousFiles) => [
        ...previousFiles,
        ...allowedFiles,
      ]
    );

    setUploadStatus("selected");

    console.log(
      "Selected files:",
      allowedFiles
    );

    event.target.value = "";
  };


  // =========================================
  // REMOVE SELECTED FILE
  // =========================================

  const handleRemoveFile = (
    indexToRemove
  ) => {
    setSelectedFiles(
      (previousFiles) =>
        previousFiles.filter(
          (_, index) =>
            index !== indexToRemove
        )
    );

    if (selectedFiles.length <= 1) {
      setUploadStatus("idle");
    }
  };


  // =========================================
  // UPLOAD DOCUMENTS
  // =========================================

  const handleUploadFiles = async () => {
    if (selectedFiles.length === 0) {
      return;
    }

    try {
      // -------------------------------
      // STEP 1 — UPLOADING
      // -------------------------------

      setUploadStatus("uploading");

      let lastUploadedDocument = null;

      for (const file of selectedFiles) {
        console.log(
          "Uploading:",
          file.name
        );

        const uploadedDocument =
          await uploadDocument(file);

        console.log(
          "Upload response:",
          uploadedDocument
        );

        const extension = file.name
          .split(".")
          .pop()
          .toUpperCase();

        const document = {
          id:
            uploadedDocument?.document_id ||
            uploadedDocument?.id,

          name:
            uploadedDocument?.filename ||
            uploadedDocument?.name ||
            file.name,

          type:
            uploadedDocument?.type ||
            extension,

          status: "Ready",
        };

        lastUploadedDocument =
          document;
      }


      // -------------------------------
      // ATTACH UPLOADED DOCUMENT
      // -------------------------------

      if (lastUploadedDocument) {
        setSelectedDocument(
          lastUploadedDocument
        );

        setAttachedDocument(
          lastUploadedDocument
        );
      }


      // -------------------------------
      // STEP 2 — PROCESSING
      // -------------------------------

      setUploadStatus("processing");

      // Simulate document processing
      // for frontend development.
      await new Promise((resolve) =>
        setTimeout(resolve, 1000)
      );


      // -------------------------------
      // STEP 3 — READY
      // -------------------------------

      setUploadStatus("ready");

      // Clear temporary selected files.
      setSelectedFiles([]);

    } catch (error) {
      console.error(
        "Document upload error:",
        error
      );

      setUploadStatus("error");
    }
  };


  // =========================================
  // ASK DOCUMENT QUESTION
  // =========================================

  const handleDocumentQuestion = async (currentQuestion) => {
    if (!selectedDocument) {
    return;
    }

  setRagLoading(true);
  setRagError("");
  setRagResults([]);
  setResponses([]);

  try {
    const data = await answerDocumentQuestion(
      currentQuestion,
      5
    );

    console.log("RAG + Multi-LLM response:", data);

    const sources = data.sources || [];

    setRagResults(sources);

    const geminiAnswer = data.responses?.gemini || "";
    const nemotronAnswer = data.responses?.nemotron || "";

    const documentResponses = [
      {
        provider: "Gemini",
        answer: geminiAnswer,
        latency: 0,
        success:
          !geminiAnswer.startsWith(
            "Error generating response:"
          ),
        loading: false,
      },

      {
        provider: "Nemotron",
        answer: nemotronAnswer,
        latency: 0,
        success:
          !nemotronAnswer.startsWith(
            "Error generating response:"
          ),
        loading: false,
      },
    ];

    setResponses(documentResponses);


    // =======================================
    // SAVE DOCUMENT QUESTION TO HISTORY
    // =======================================

    saveToHistory({
      question: currentQuestion,
      responses: documentResponses,
      type: "document",
      document: selectedDocument,
      sources,
    });

  } catch (error) {
    console.error(
      "RAG + Multi-LLM error:",
      error
    );

    setRagError(
      error.message ||
        "Unable to get information from the document."
    );

    setResponses([
      {
        provider: "Gemini",
        answer: "",
        latency: 0,
        success: false,
        loading: false,
      },
      {
        provider: "Nemotron",
        answer: "",
        latency: 0,
        success: false,
        loading: false,
      },
    ]);
  } finally {
    setRagLoading(false);
  }
};

  // =========================================
  // DAY 1 — ASK MULTI-LLM
  // =========================================

  const handleAsk = async () => {
    if (!question.trim()) {
      return;
    }

    const currentQuestion = question.trim();

    // Show the question in the conversation
    setSubmittedQuestion(currentQuestion);

    // Clear the input box
    setQuestion("");

    // =======================================
    // DOCUMENT QUESTION
    // =======================================

    if (selectedDocument) {
      await handleDocumentQuestion(
        currentQuestion
      );

      return;
    }


    // =======================================
    // NORMAL MULTI-LLM QUESTION
    // =======================================

    setLoading(true);

    // Show loading cards immediately
    setResponses([
      {
        provider: "Gemini",
        answer: "",
        latency: 0,
        success: true,
        loading: true,
      },

      {
        provider: "Nemotron",
        answer: "",
        latency: 0,
        success: true,
        loading: true,
      },
    ]);

    try {
  const data = await compareModels(
    currentQuestion,
    conversationId
  );

  console.log("Multi-LLM response:", data);

  // Store the ID returned by the backend.
  setConversationId(data.conversationId);

  // Display Gemini and Nemotron responses.
  setResponses(data.responses);

  // Save the question, responses, and backend ID.
  saveToHistory({
    question: currentQuestion,
    responses: data.responses,
    type: "normal",
    conversationId: data.conversationId,
  });
} catch (error) {
  console.error("Multi-LLM error:", error);

  setResponses([
    {
      provider: "Gemini",
      answer: "",
      latency: 0,
      success: false,
      loading: false,
    },
    {
      provider: "Nemotron",
      answer: "",
      latency: 0,
      success: false,
      loading: false,
    },
  ]);
} finally {
  setLoading(false);
}
};

  // =========================================
  // UI
  // =========================================

  return (
    <div
      className={`app ${
        submittedQuestion
          ? "chat-active"
          : ""
      }`}
    >

      <div className="main-container">

      {/* ===================================
          HISTORY BUTTON
      =================================== */}

        <button
          type="button"
          className="history-button"
          onClick={() =>
            setShowHistory(true)
          }
        >
          <span className="history-button-icon">
            ◷
          </span>

          <span>
            History
          </span>
        </button>

        {/* ===================================
            WELCOME
        =================================== */}

        {!submittedQuestion && (
          <div className="welcome-section">

            <div className="ai-orb">
              ✦
            </div>

            <h1>
              Multi-LLM Evaluation Platform
            </h1>

            <p className="subtitle">
              Compare AI models using the same
              question
            </p>

          </div>
        )}


        {/* ===================================
            CONVERSATION
        =================================== */}

        {submittedQuestion && (
          <div className="conversation-area">


            {/* USER QUESTION */}

            <div className="user-question">

              <div className="user-avatar">
                You
              </div>

              <div className="question-bubble">
                {submittedQuestion}
              </div>

            </div>


            {/* =================================
                DOCUMENT RESPONSE
            ================================= */}

            {selectedDocument && (
              <div className="document-response-area">

                <div className="document-response-header">

                  <span>
                    📄
                  </span>

                  <div>

                    <strong>
                      {selectedDocument.name}
                    </strong>

                    <span>
                      Document-based response
                    </span>

                  </div>

                </div>


                {/* RAG LOADING */}

                {ragLoading && (
                  <div className="rag-loading">

                    <span>
                      ⌕
                    </span>

                    <span>
                      Searching document...
                    </span>

                  </div>
                )}


                {/* RAG ERROR */}

                {ragError && (
                  <div className="rag-error">

                    <span>
                      ⚠
                    </span>

                    <div>

                      <strong>
                        Unable to retrieve
                        document information
                      </strong>

                      <p>
                        {ragError}
                      </p>

                    </div>

                  </div>
                )}


                {/* DOCUMENT AI RESPONSES */}

                {!ragLoading &&
                  !ragError &&
                  ragResults.length > 0 && (

                  <div className="rag-result-area">

                    <div className="responses-area">

                      <h2>
                        AI Model Responses
                      </h2>

                      <ComparisonView
                        responses={responses}
                      />

                    </div>

                    <SourceList
                      sources={ragResults}
                    />

                  </div>
                )}

                {/* NO RESULT */}

                {!ragLoading &&
                  !ragError &&
                  ragResults.length === 0 && (

                  <div className="rag-no-result">

                    No relevant information
                    was found in the document.

                  </div>
                )}

              </div>
            )}


            {/* =================================
                NORMAL MULTI-LLM RESPONSE
            ================================= */}

            {!selectedDocument && (
              <div className="responses-area">

                <h2>
                  AI Model Responses
                </h2>

                <ComparisonView
                  responses={responses}
                />

              </div>
            )}

          </div>
        )}


        {/* ===================================
            CHAT COMPOSER
        =================================== */}

        <div className="question-bar-container">

          <div className="composer-wrapper">


            {/* =================================
                ATTACHMENT MENU
            ================================= */}

            {showAttachmentMenu && (
              <div className="attachment-menu">

                <button
                  type="button"
                  className="attachment-menu-item"
                  onClick={
                    handleUploadFilesClick
                  }
                >

                  <span>
                    📄
                  </span>

                  <span>
                    Upload files
                  </span>

                </button>


                <button
                  type="button"
                  className="attachment-menu-item"
                  onClick={() =>
                    console.log(
                      "Add folder clicked"
                    )
                  }
                >

                  <span>
                    📁
                  </span>

                  <span>
                    Add folder
                  </span>

                </button>


                <button
                  type="button"
                  className="attachment-menu-item"
                  onClick={() =>
                    console.log(
                      "Document library clicked"
                    )
                  }
                >

                  <span>
                    📚
                  </span>

                  <span>
                    Document library
                  </span>

                </button>

              </div>
            )}


            {/* =================================
                HIDDEN FILE INPUT
            ================================= */}

            <input
              ref={fileInputRef}
              type="file"
              accept=".pdf,.docx,.txt"
              multiple
              onChange={
                handleFilesSelected
              }
              hidden
            />


            {/* =================================
                SELECTED FILES
            ================================= */}

            {selectedFiles.length > 0 && (
              <div className="selected-files-container">

                {selectedFiles.map(
                  (file, index) => (

                    <div
                      className="selected-file-chip"
                      key={`${file.name}-${index}`}
                    >

                      <span className="selected-file-icon">
                        📄
                      </span>

                      <div className="selected-file-details">

                        <strong>
                          {file.name}
                        </strong>

                        <span>
                          {(
                            file.size /
                            (1024 * 1024)
                          ).toFixed(2)}{" "}
                          MB
                        </span>

                      </div>

                      <button
                        type="button"
                        className="remove-file-button"
                        onClick={() =>
                          handleRemoveFile(
                            index
                          )
                        }
                        title="Remove file"
                      >
                        ×
                      </button>

                    </div>

                  )
                )}

              </div>
            )}


            {/* =================================
                ATTACHED DOCUMENT
            ================================= */}

            {attachedDocument && (
              <div className="attached-document">

                <div className="attached-document-icon">
                  📄
                </div>

                <div className="attached-document-info">

                  <strong>
                    {attachedDocument.name}
                  </strong>

                  <span>
                    {attachedDocument.type}
                    {" • "}
                    Ready
                  </span>

                </div>

                <button
                  type="button"
                  className="remove-attached-document"
                  onClick={() => {

                    setAttachedDocument(null);

                    setSelectedDocument(null);

                    setRagResults([]);

                    setRagError("");

                    setUploadStatus("idle");

                  }}
                  title="Remove document"
                >
                  ×
                </button>

              </div>
            )}


            {/* =================================
                UPLOAD BUTTON
            ================================= */}

            {selectedFiles.length > 0 &&
              uploadStatus === "selected" && (

              <button
                type="button"
                className="upload-documents-button"
                onClick={
                  handleUploadFiles
                }
              >
                Upload Documents
              </button>

            )}


            {/* =================================
                UPLOADING
            ================================= */}

            {uploadStatus === "uploading" && (

              <div className="upload-status uploading">

                <span>
                  ↑
                </span>

                <span>
                  Uploading...
                </span>

              </div>

            )}


            {/* =================================
                PROCESSING
            ================================= */}

            {uploadStatus === "processing" && (

              <div className="upload-status processing">

                <span>
                  ⚙
                </span>

                <span>
                  Processing document...
                </span>

              </div>

            )}


            {/* =================================
                READY
            ================================= */}

            {uploadStatus === "ready" &&
              attachedDocument && (

              <div className="upload-status ready">

                <span>
                  ✓
                </span>

                <span>
                  Document Ready
                </span>

              </div>

            )}


            {/* =================================
                ERROR
            ================================= */}

            {uploadStatus === "error" && (

              <div className="upload-status error">

                <span>
                  ⚠
                </span>

                <span>
                  Upload failed.
                  Please try again.
                </span>

              </div>

            )}


            {/* =================================
                MAIN CHAT INPUT
            ================================= */}

            <QuestionInput
              question={question}
              setQuestion={setQuestion}
              onAsk={handleAsk}
              onAttachmentClick={
                handleAttachmentClick
              }
            />

          </div>

        </div>

      </div>
      {/* ===================================
          HISTORY PANEL
      =================================== */}

      {showHistory && (
        <History
          history={history}
          onSelect={handleHistorySelect}
          onClear={handleClearHistory}
          onClose={() =>
            setShowHistory(false)
          }
        />
      )}
    </div>
  );
}


export default App;


