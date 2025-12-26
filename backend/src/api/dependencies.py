"""API route dependencies.

Provides shared dependencies for route handlers.
"""
from src.db.postgres import PostgresDatabase, get_db
from src.services.embedding import EmbeddingService, get_embedding_service
from src.services.llm import LLMService, get_llm_service
from src.services.qdrant import QdrantService, get_qdrant_service
from src.services.rag_service import RAGService, get_rag_service


async def get_qdrant() -> QdrantService:
    """Get Qdrant service dependency."""
    return await get_qdrant_service()


async def get_embedding() -> EmbeddingService:
    """Get embedding service dependency."""
    return await get_embedding_service()


async def get_llm() -> LLMService:
    """Get LLM service dependency."""
    return await get_llm_service()


async def get_rag() -> RAGService:
    """Get RAG service dependency."""
    return await get_rag_service()
