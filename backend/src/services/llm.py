"""LLM service for OpenAI GPT-4o and Cohere Command chat completions.

Generates responses grounded in retrieved context.
"""
import logging
from typing import List, Optional, Union

import cohere
from openai import AsyncOpenAI

from src.config import LLMProvider, get_settings
from src.models.entities import RetrievedChunk
from src.utils.metrics import track_service_latency

logger = logging.getLogger(__name__)


class LLMService:
    """Service for generating chat responses using OpenAI GPT-4o or Cohere Command."""

    def __init__(self):
        settings = get_settings()
        self.provider = settings.llm_provider
        self.model = settings.llm_model
        self._init_client(settings)

    def _init_client(self, settings) -> None:
        """Initialize the appropriate LLM client."""
        if self.provider == LLMProvider.OPENAI:
            api_key = settings.openai_api_key or settings.openai_api_key
            self.client = AsyncOpenAI(api_key=api_key)
            logger.info(f"LLM service initialized with OpenAI, model: {self.model}")
        else:
            # Cohere Command uses the same API key as embeddings
            self.client = cohere.AsyncClient(api_key=settings.cohere_api_key)
            logger.info(f"LLM service initialized with Cohere, model: {self.model}")

    def _build_system_prompt(self, mode: str = "global") -> str:
        """Build the system prompt for the given mode.

        Args:
            mode: Chat mode (global or selection).

        Returns:
            System prompt string.
        """
        if mode == "selection":
            return """You are a helpful tutor for the Physical AI & Humanoid Robotics course.
Answer the user's question based ONLY on the provided context (the selected text).
Do not use any external knowledge or information not present in the context.
If you cannot answer the question from the context, say so clearly.

Provide clear, educational explanations that help students understand the concepts."""
        else:
            return """You are a helpful tutor for the Physical AI & Humanoid Robotics course.
Answer questions based ONLY on the provided context from the course modules.
If the answer is not in the context, say so clearly.
Cite your sources using the format: [Module X, Chapter Y]

Provide clear, educational explanations that help students understand the concepts."""

    def _build_user_prompt(
        self, query: str, chunks: List[RetrievedChunk], mode: str = "global"
    ) -> str:
        """Build the user prompt with context.

        Args:
            query: User's question.
            chunks: Retrieved context chunks.
            mode: Chat mode.

        Returns:
            Complete user prompt string.
        """
        context_parts = []
        for chunk in chunks:
            module = chunk.chunk.module_name
            chapter = chunk.chunk.chapter_name
            content = chunk.chunk.content_text
            context_parts.append(f"[Module: {module}, Chapter: {chapter}]\n{content}")

        context = "\n\n".join(context_parts)

        return f"""Context:
{context}

---
Question: {query}

Answer the question based on the context above. If the context doesn't contain the answer, say so."""

    async def generate_response(
        self,
        query: str,
        chunks: List[RetrievedChunk],
        mode: str = "global",
    ) -> str:
        """Generate a response grounded in the retrieved context.

        Args:
            query: User's question.
            chunks: Retrieved context chunks.
            mode: Chat mode (global or selection).

        Returns:
            Generated response text.
        """
        if self.provider == LLMProvider.OPENAI:
            return await self._generate_openai_response(query, chunks, mode)
        else:
            return await self._generate_cohere_response(query, chunks, mode)

    async def _generate_openai_response(
        self,
        query: str,
        chunks: List[RetrievedChunk],
        mode: str = "global",
    ) -> str:
        """Generate response using OpenAI."""
        with track_service_latency("openai-chat"):
            try:
                system_prompt = self._build_system_prompt(mode)
                user_prompt = self._build_user_prompt(query, chunks, mode)

                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    temperature=0.3,
                    max_tokens=2000,
                )

                content = response.choices[0].message.content
                logger.debug(f"Generated OpenAI response with {len(content)} characters")
                return content
            except Exception as e:
                logger.error(f"OpenAI LLM response generation failed: {e}")
                raise

    async def _generate_cohere_response(
        self,
        query: str,
        chunks: List[RetrievedChunk],
        mode: str = "global",
    ) -> str:
        """Generate response using Cohere Command."""
        with track_service_latency("cohere-chat"):
            try:
                system_prompt = self._build_system_prompt(mode)
                user_prompt = self._build_user_prompt(query, chunks, mode)

                response = await self.client.chat(
                    model=self.model,
                    message=user_prompt,
                    preamble=system_prompt,
                    temperature=0.3,
                    max_tokens=2000,
                )

                content = response.text
                logger.debug(f"Generated Cohere response with {len(content)} characters")
                return content
            except Exception as e:
                logger.error(f"Cohere LLM response generation failed: {e}")
                raise

    async def generate_selection_response(
        self, selection: str, query: str
    ) -> str:
        """Generate a response based on selected text only.

        Args:
            selection: User-selected text from frontend.
            query: User's question about the selection.

        Returns:
            Generated response text.
        """
        if self.provider == LLMProvider.OPENAI:
            return await self._generate_openai_selection_response(selection, query)
        else:
            return await self._generate_cohere_selection_response(selection, query)

    async def _generate_openai_selection_response(
        self, selection: str, query: str
    ) -> str:
        """Generate selection response using OpenAI."""
        with track_service_latency("openai-chat"):
            try:
                system_prompt = self._build_system_prompt("selection")

                response = await self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {
                            "role": "user",
                            "content": f"Selected text:\n\n{selection}\n\n---\n\nQuestion: {query}",
                        },
                    ],
                    temperature=0.3,
                    max_tokens=2000,
                )

                content = response.choices[0].message.content
                return content
            except Exception as e:
                logger.error(f"OpenAI selection response generation failed: {e}")
                raise

    async def _generate_cohere_selection_response(
        self, selection: str, query: str
    ) -> str:
        """Generate selection response using Cohere."""
        with track_service_latency("cohere-chat"):
            try:
                system_prompt = self._build_system_prompt("selection")
                user_message = f"Selected text:\n\n{selection}\n\n---\n\nQuestion: {query}"

                response = await self.client.chat(
                    model=self.model,
                    message=user_message,
                    preamble=system_prompt,
                    temperature=0.3,
                    max_tokens=2000,
                )

                return response.text
            except Exception as e:
                logger.error(f"Cohere selection response generation failed: {e}")
                raise


# Global LLM service instance (lazy initialization)
_llm_service: Union[LLMService, None] = None


async def get_llm_service() -> LLMService:
    """Get the LLM service instance (lazy initialization).

    Returns:
        LLMService: The configured LLM service.
    """
    global _llm_service
    if _llm_service is None:
        _llm_service = LLMService()
    return _llm_service
