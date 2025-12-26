"""Embedding service for OpenAI and Cohere text embeddings.

Generates vector embeddings for text chunks and queries.
Supports multiple embedding providers: OpenAI (text-embedding-3-small) and
Cohere (embed-multilingual-v3.0).
"""
import logging
from typing import List, Union

import cohere
from openai import AsyncOpenAI

from src.config import EmbeddingProvider, get_settings
from src.utils.metrics import track_service_latency

logger = logging.getLogger(__name__)


class EmbeddingService:
    """Service for generating text embeddings using OpenAI or Cohere."""

    def __init__(self):
        settings = get_settings()
        self.provider = settings.embedding_provider
        self.model = settings.embedding_model
        self.dimensions = settings.embedding_dimensions

        if self.provider == EmbeddingProvider.OPENAI:
            self._init_openai(settings.openai_api_key)
        else:
            self._init_cohere(settings.cohere_api_key)

    def _init_openai(self, api_key: str) -> None:
        """Initialize OpenAI client."""
        self.client = AsyncOpenAI(api_key=api_key)
        logger.info(f"Embedding service initialized with OpenAI, model: {self.model}")

    def _init_cohere(self, api_key: str) -> None:
        """Initialize Cohere client."""
        self.client = cohere.AsyncClient(api_key=api_key)
        logger.info(f"Embedding service initialized with Cohere, model: {self.model}")

    async def embed_text(self, text: str) -> List[float]:
        """Generate an embedding for a single text.

        Args:
            text: The text to embed.

        Returns:
            List of embedding dimensions.

        Raises:
            Exception: If embedding generation fails.
        """
        if self.provider == EmbeddingProvider.OPENAI:
            return await self._embed_openai(text)
        else:
            return await self._embed_cohere(text)

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts.

        Args:
            texts: List of texts to embed.

        Returns:
            List of embeddings.

        Raises:
            Exception: If embedding generation fails.
        """
        if not texts:
            return []

        if self.provider == EmbeddingProvider.OPENAI:
            return await self._embed_batch_openai(texts)
        else:
            return await self._embed_batch_cohere(texts)

    async def embed_query(self, query: str) -> List[float]:
        """Generate an embedding for a search query.

        Args:
            query: The search query.

        Returns:
            Query embedding vector.
        """
        return await self.embed_text(query)

    async def _embed_openai(self, text: str) -> List[float]:
        """Generate embedding using OpenAI."""
        with track_service_latency("openai-embed"):
            try:
                response = await self.client.embeddings.create(
                    model=self.model,
                    input=text,
                    dimensions=self.dimensions,
                )
                embedding = response.data[0].embedding
                logger.debug(f"Generated OpenAI embedding with {len(embedding)} dimensions")
                return embedding
            except Exception as e:
                logger.error(f"OpenAI embedding generation failed: {e}")
                raise

    async def _embed_batch_openai(self, texts: List[str]) -> List[List[float]]:
        """Generate batch embeddings using OpenAI."""
        with track_service_latency("openai-embed_batch"):
            try:
                # Batch embeddings for efficiency (max 2048 items per request)
                response = await self.client.embeddings.create(
                    model=self.model,
                    input=texts,
                    dimensions=self.dimensions,
                )
                embeddings = [data.embedding for data in response.data]
                logger.debug(f"Generated {len(embeddings)} OpenAI embeddings")
                return embeddings
            except Exception as e:
                logger.error(f"OpenAI batch embedding generation failed: {e}")
                raise

    async def _embed_cohere(self, text: str) -> List[float]:
        """Generate embedding using Cohere."""
        with track_service_latency("cohere-embed"):
            try:
                response = await self.client.embed(
                    model=self.model,
                    texts=[text],
                    input_type="search_document",
                    embedding_types=["float"],
                )
                embedding = response.embeddings.float[0]
                logger.debug(f"Generated Cohere embedding with {len(embedding)} dimensions")
                return embedding
            except Exception as e:
                logger.error(f"Cohere embedding generation failed: {e}")
                raise

    async def _embed_batch_cohere(self, texts: List[str]) -> List[List[float]]:
        """Generate batch embeddings using Cohere."""
        with track_service_latency("cohere-embed_batch"):
            try:
                # Cohere allows batching with reasonable batch sizes
                response = await self.client.embed(
                    model=self.model,
                    texts=texts,
                    input_type="search_document",
                    embedding_types=["float"],
                )
                embeddings = response.embeddings.float
                logger.debug(f"Generated {len(embeddings)} Cohere embeddings")
                return embeddings
            except Exception as e:
                logger.error(f"Cohere batch embedding generation failed: {e}")
                raise


# Global embedding service instance
embedding_service: Union[EmbeddingService, None] = None


async def get_embedding_service() -> EmbeddingService:
    """Get the embedding service instance (lazy initialization).

    Returns:
        EmbeddingService: The configured embedding service.
    """
    global embedding_service
    if embedding_service is None:
        embedding_service = EmbeddingService()
    return embedding_service
