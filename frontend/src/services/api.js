const API_BASE_URL = "http://localhost:8000";

// =========================================
// DAY 1 — MULTI-LLM
// =========================================

export async function compareModels(prompt, conversationId = null) {
  const startTime = performance.now();

  const response = await fetch(
    `${API_BASE_URL}/api/compare`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        prompt,
        conversation_id: conversationId,
      }),
    }
  );

  if (!response.ok) {
    let errorMessage = "Failed to compare models";

    try {
      const errorData = await response.json();

      if (errorData.detail) {
        errorMessage = errorData.detail;
      }
    } catch {
      // Keep the default error message
    }

    throw new Error(errorMessage);
  }

  const data = await response.json();

  const latency = (
    (performance.now() - startTime) /
    1000
  ).toFixed(2);

  const responses = [
    {
      provider: "Gemini",
      answer: data.responses.gemini,
      latency,
      success:
        !data.responses.gemini?.startsWith(
          "Error generating response:"
        ),
      loading: false,
    },
    {
      provider: "Nemotron",
      answer: data.responses.nemotron,
      latency,
      success:
        !data.responses.nemotron?.startsWith(
          "Error generating response:"
        ),
      loading: false,
    },
  ];

  return {
    conversationId: data.conversation_id,
    responses,
  };
}

// =========================================
// DAY 2 — DOCUMENT UPLOAD
// =========================================

export async function uploadDocument(file) {
  if (!file) {
    throw new Error("No document selected");
  }

  const formData = new FormData();

  formData.append("file", file);

  const response = await fetch(
    `${API_BASE_URL}/api/rag/upload`,
    {
      method: "POST",
      body: formData,
    }
  );

  if (!response.ok) {
    let errorMessage = "Failed to upload document";

    try {
      const errorData = await response.json();

      if (errorData.detail) {
        errorMessage = errorData.detail;
      }
    } catch {
      // Keep default error message
    }

    throw new Error(errorMessage);
  }

  return response.json();
};


// =========================================
// DAY 2 — RAG + MULTI-LLM ANSWER
// =========================================

export async function answerDocumentQuestion(
  question,
  topK = 5
) {
  if (!question.trim()) {
    throw new Error("Question cannot be empty");
  }

  const response = await fetch(
    `${API_BASE_URL}/api/rag/answer`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        question,
        top_k: topK,
      }),
    }
  );

  if (!response.ok) {
    let errorMessage = "Failed to answer document question";

    try {
      const errorData = await response.json();

      if (errorData.detail) {
        errorMessage = errorData.detail;
      }
    } catch {
      // Keep default error message
    }

    throw new Error(errorMessage);
  }

  return response.json();
}