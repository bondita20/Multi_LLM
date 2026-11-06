def build_rag_prompt(
    question: str,
    context: str,
) -> str:
    """
    Build a grounded prompt for LLMs using retrieved document context.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not context or not context.strip():
        raise ValueError("Context cannot be empty.")

    return f"""
You are an enterprise document assistant.

Answer the user's question using ONLY the information provided
in the document context below.

Rules:
1. Do not use outside knowledge.
2. Do not invent or assume information.
3. If the answer cannot be found in the provided context,
   clearly state that the information is not available in
   the uploaded documents.
4. Give a concise and direct answer.
5. Preserve important numbers, dates, names, and policy details
   exactly as supported by the context.

Document Context:
-----------------
{context}
-----------------

User Question:
{question}

Answer:
""".strip()