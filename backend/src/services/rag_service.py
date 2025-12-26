"""RAG (Retrieval-Augmented Generation) service.

Orchestrates the retrieval and generation pipeline.
"""
import logging
import time
from typing import List, Optional, Tuple

from src.config import get_settings
from src.models.entities import (
    ChatMode,
    ChatSession,
    ChapterChunk,
    RetrievedChunk,
)
from src.models.schemas import ChatResponse, Source
from src.services.embedding import EmbeddingService, get_embedding_service
from src.services.llm import LLMService, get_llm_service
from src.services.qdrant import QdrantService, get_qdrant_service
from src.utils.errors import (
    ChatError,
    NoRelevantContentError,
    RetrievalError,
)
from src.utils.metrics import track_request, track_service_latency

logger = logging.getLogger(__name__)


class RAGService:
    """Core RAG service orchestrating retrieval and generation."""

    def __init__(
        self,
        embedding_service: EmbeddingService,
        llm_service: LLMService,
        qdrant_service: QdrantService,
    ):
        self.embedding = embedding_service
        self.llm = llm_service
        self.qdrant = qdrant_service
        settings = get_settings()
        self.relevance_threshold = settings.relevance_threshold
        self.max_chunks = settings.max_chunks

    async def chat(
        self,
        query: str,
        max_chunks: Optional[int] = None,
        request_id: str = "",
    ) -> ChatResponse:
        """Process a chat query using global book mode.

        Args:
            query: User's question.
            max_chunks: Optional override for max chunks to retrieve.
            request_id: Request identifier for tracing.

        Returns:
            ChatResponse with generated answer and sources.
        """
        logger.info(f"Processing chat query: {query[:100]}...")

        # Step 1: Generate query embedding
        with track_service_latency("embedding"):
            query_embedding = await self.embedding.embed_query(query)

        # Step 2: Retrieve relevant chunks
        chunks = await self._retrieve_chunks(
            query_embedding,
            max_chunks or self.max_chunks,
        )

        if not chunks:
            raise NoRelevantContentError(query)

        # Step 3: Generate response
        with track_service_latency("llm"):
            response_text = await self.llm.generate_response(query, chunks, mode="global")

        # Step 4: Build sources
        sources = self._build_sources(chunks)

        return ChatResponse(
            response=response_text,
            sources=sources,
            retrieved_chunks=len(chunks),
        )

    async def chat_selection(
        self,
        selection: str,
        query: str,
        request_id: str = "",
    ) -> ChatResponse:
        """Process a chat query using selection-constrained mode.

        Args:
            selection: User-selected text from frontend.
            query: User's question about the selection.
            request_id: Request identifier for tracing.

        Returns:
            ChatResponse with generated answer.
        """
        logger.info(f"Processing selection query: {query[:100]}...")

        # Generate response directly from selection (no retrieval)
        with track_service_latency("llm"):
            response_text = await self.llm.generate_selection_response(selection, query)

        return ChatResponse(
            response=response_text,
            sources=[],  # No sources for selection mode
            retrieved_chunks=0,
        )

    async def _retrieve_chunks(
        self, query_embedding: List[float], limit: int
    ) -> List[RetrievedChunk]:
        """Retrieve relevant chunks from the vector database.

        Args:
            query_embedding: Query vector.
            limit: Maximum chunks to retrieve.

        Returns:
            List of retrieved chunks with relevance scores.
        """
        with track_service_latency("qdrant-search"):
            results = await self.qdrant.search(
                query_embedding=query_embedding,
                limit=limit,
                threshold=self.relevance_threshold,
            )

        chunks = []
        for result in results:
            payload = result["payload"]
            chunk = ChapterChunk(
                id=result["id"],
                module_name=payload["module_name"],
                module_slug=payload["module_slug"],
                chapter_name=payload["chapter_name"],
                chapter_slug=payload["chapter_slug"],
                source_path=payload["source_path"],
                content_hash=payload["content_hash"],
                content_text=payload["content_text"],
                chunk_index=payload["chunk_index"],
            )
            chunks.append(
                RetrievedChunk(chunk=chunk, relevance_score=result["score"])
            )

        return chunks

    def _build_sources(self, chunks: List[RetrievedChunk]) -> List[Source]:
        """Build source citations from retrieved chunks.

        Args:
            chunks: Retrieved chunks with relevance scores.

        Returns:
            List of source citations.
        """
        sources = []
        for chunk in chunks:
            sources.append(
                Source(
                    module=chunk.chunk.module_name,
                    chapter=chunk.chunk.chapter_name,
                    relevance_score=chunk.relevance_score,
                )
            )
        return sources


async def get_rag_service() -> RAGService:
    """Get the RAG service instance with all dependencies."""
    embedding = await get_embedding_service()
    llm = await get_llm_service()
    qdrant = await get_qdrant_service()
    return RAGService(
        embedding_service=embedding,
        llm_service=llm,
        qdrant_service=qdrant,
    )
