"""Qdrant vector database service.

Manages vector storage and semantic search operations.
"""
import logging
from typing import List, Optional

from qdrant_client import AsyncQdrantClient
from qdrant_client.models import (
    Distance,
    PointStruct,
    VectorParams,
)

from src.config import get_settings
from src.models.entities import ChapterChunk
from src.utils.metrics import track_service_latency

logger = logging.getLogger(__name__)

COLLECTION_NAME = "book_chapters"


class QdrantService:
    """Service for Qdrant Cloud vector database operations."""

    def __init__(self):
        settings = get_settings()
        self.client = AsyncQdrantClient(
            url=settings.qdrant_url,
            api_key=settings.qdrant_api_key,
        )
        self.collection_name = COLLECTION_NAME
        self.vector_size = settings.embedding_dimensions  # Dynamic based on embedding provider

    async def connect(self) -> None:
        """Establish connection to Qdrant Cloud."""
        try:
            # Check if collection exists, create if not
            collections = await self.client.get_collections()
            collection_names = [c.name for c in collections.collections]

            if self.collection_name not in collection_names:
                await self.client.create_collection(
                    collection_name=self.collection_name,
                    vectors_config=VectorParams(
                        size=self.vector_size,
                        distance=Distance.COSINE,
                    ),
                )
                logger.info(f"Created Qdrant collection: {self.collection_name}")
            else:
                logger.info(f"Using existing Qdrant collection: {self.collection_name}")
        except Exception as e:
            logger.error(f"Failed to connect to Qdrant: {e}")
            raise

    async def disconnect(self) -> None:
        """Close Qdrant connection."""
        await self.client.close()
        logger.info("Disconnected from Qdrant")

    async def health_check(self) -> dict:
        """Check Qdrant connectivity."""
        try:
            start = __import__("time").perf_counter()
            await self.client.get_collections()
            latency_ms = int((__import__("time").perf_counter() - start) * 1000)
            return {"status": "connected", "latency_ms": latency_ms}
        except Exception as e:
            logger.error(f"Qdrant health check failed: {e}")
            return {"status": "error", "latency_ms": None, "error": str(e)}

    async def upsert_chunks(
        self, chunks: List[ChapterChunk], embeddings: List[List[float]]
    ) -> None:
        """Store chunks and their embeddings in Qdrant.

        Args:
            chunks: List of chapter chunks to store.
            embeddings: Corresponding list of embeddings.
        """
        if not chunks or not embeddings:
            return

        with track_service_latency("qdrant-upsert"):
            try:
                points = []
                for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
                    point = PointStruct(
                        id=str(chunk.id),
                        vector=embedding,
                        payload={
                            "module_name": chunk.module_name,
                            "module_slug": chunk.module_slug,
                            "chapter_name": chunk.chapter_name,
                            "chapter_slug": chunk.chapter_slug,
                            "source_path": chunk.source_path,
                            "content_hash": chunk.content_hash,
                            "content_text": chunk.content_text,
                            "chunk_index": chunk.chunk_index,
                        },
                    )
                    points.append(point)

                await self.client.upsert(
                    collection_name=self.collection_name,
                    points=points,
                )
                logger.info(f"Upserted {len(points)} chunks to Qdrant")
            except Exception as e:
                logger.error(f"Failed to upsert chunks to Qdrant: {e}")
                raise

    async def search(
        self, query_embedding: List[float], limit: int = 5, threshold: float = 0.7
    ) -> List[dict]:
        """Search for similar chunks using semantic similarity.

        Args:
            query_embedding: Query vector.
            limit: Maximum number of results.
            threshold: Minimum relevance score (0.0 to 1.0).

        Returns:
            List of matching chunks with relevance scores.
        """
        with track_service_latency("qdrant-search"):
            try:
                # Use query_points for newer qdrant-client versions
                results = await self.client.query_points(
                    collection_name=self.collection_name,
                    query=query_embedding,
                    limit=limit,
                    score_threshold=threshold,
                )

                matches = []
                for hit in results.points:
                    matches.append({
                        "id": hit.id,
                        "score": hit.score,
                        "payload": hit.payload,
                    })

                logger.debug(f"Search returned {len(matches)} results above threshold {threshold}")
                return matches
            except Exception as e:
                logger.error(f"Qdrant search failed: {e}")
                raise

    async def get_collection_count(self) -> int:
        """Get the total number of points in the collection."""
        try:
            collection_info = await self.client.get_collection(
                collection_name=self.collection_name
            )
            return collection_info.points_count
        except Exception as e:
            logger.error(f"Failed to get collection count: {e}")
            return 0


# Global Qdrant service instance
qdrant_service = QdrantService()


async def get_qdrant_service() -> QdrantService:
    """Get the Qdrant service instance."""
    return qdrant_service
