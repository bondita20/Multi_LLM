from multillm.manager import MultiLLMManager

from backend.services.rag_prompt import build_rag_prompt
from backend.services.rag_service import RAGService


class RAGLLMService:
    """
    Coordinates document retrieval with the Multi-LLM system.
    """

    def __init__(self):
        self.rag_service = RAGService()
        self.llm_manager = MultiLLMManager()

    async def answer(
        self,
        question: str,
        top_k: int = 5,
    ) -> dict:
        """
        Retrieve relevant document context and generate
        responses from all available LLM providers.
        """

        rag_result = self.rag_service.query(
            question=question,
            top_k=top_k,
        )

        context = rag_result["context"]

        if not context:
            return {
                "question": question,
                "responses": {},
                "sources": [],
                "message": (
                    "No relevant information was found "
                    "in the uploaded documents."
                ),
            }

        prompt = build_rag_prompt(
            question=question,
            context=context,
        )

        responses = await self.llm_manager.compare(
            prompt=prompt,
        )

        return {
            "question": question,
            "responses": responses,
            "sources": rag_result["sources"],
        }