"""PostgreSQL database operations for Neon Serverless Postgres.

Provides async database access for metadata storage.
"""
import json
import logging
from contextlib import asynccontextmanager
from typing import AsyncGenerator, Optional

import asyncpg
from asyncpg import Pool

from src.config import get_settings
from src.models.entities import ChapterChunk, IngestionJob, ChatSession

logger = logging.getLogger(__name__)


class PostgresDatabase:
    """Manages PostgreSQL connections and operations."""

    def __init__(self):
        self._pool: Optional[Pool] = None

    async def connect(self) -> None:
        """Establish connection to Neon PostgreSQL."""
        settings = get_settings()
        try:
            self._pool = await asyncpg.create_pool(
                settings.neon_database_url,
                min_size=1,
                max_size=10,
                command_timeout=60,
            )
            # Test connection
            async with self._pool.acquire() as conn:
                await conn.fetchval("SELECT 1")
            logger.info("Successfully connected to Neon PostgreSQL")
        except Exception as e:
            logger.error(f"Failed to connect to PostgreSQL: {e}")
            raise

    async def disconnect(self) -> None:
        """Close all database connections."""
        if self._pool:
            await self._pool.close()
            self._pool = None
            logger.info("Disconnected from PostgreSQL")

    async def health_check(self) -> dict:
        """Check database connectivity and return status."""
        if not self._pool:
            return {"status": "disconnected", "latency_ms": None}
        try:
            async with self._pool.acquire() as conn:
                start = __import__("time").perf_counter()
                await conn.fetchval("SELECT 1")
                latency_ms = int((__import__("time").perf_counter() - start) * 1000)
                return {"status": "connected", "latency_ms": latency_ms}
        except Exception as e:
            logger.error(f"PostgreSQL health check failed: {e}")
            return {"status": "error", "latency_ms": None, "error": str(e)}

    @asynccontextmanager
    async def get_connection(self) -> AsyncGenerator[asyncpg.Connection, None]:
        """Get a database connection from the pool."""
        if not self._pool:
            raise RuntimeError("Database not connected")
        async with self._pool.acquire() as conn:
            yield conn

    async def create_tables(self) -> None:
        """Create necessary database tables if they don't exist."""
        async with self.get_connection() as conn:
            # Chapter Chunks table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS chapter_chunks (
                    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                    module_name VARCHAR(255) NOT NULL,
                    module_slug VARCHAR(100) NOT NULL,
                    chapter_name VARCHAR(255) NOT NULL,
                    chapter_slug VARCHAR(100) NOT NULL,
                    source_path VARCHAR(500) NOT NULL,
                    content_hash VARCHAR(64) NOT NULL,
                    content_text TEXT NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    UNIQUE(content_hash, chunk_index)
                )
            """)

            # Ingestion Jobs table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS ingestion_jobs (
                    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                    status VARCHAR(20) NOT NULL CHECK (status IN ('started', 'in_progress', 'completed', 'failed')),
                    files_processed INTEGER DEFAULT 0,
                    chunks_created INTEGER DEFAULT 0,
                    embeddings_created INTEGER DEFAULT 0,
                    errors JSONB DEFAULT '[]'::jsonb,
                    started_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    completed_at TIMESTAMP WITH TIME ZONE
                )
            """)

            # Chat Sessions table
            await conn.execute("""
                CREATE TABLE IF NOT EXISTS chat_sessions (
                    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
                    query TEXT NOT NULL,
                    response TEXT NOT NULL,
                    mode VARCHAR(20) NOT NULL CHECK (mode IN ('global', 'selection')),
                    retrieved_chunks INTEGER NOT NULL,
                    sources JSONB NOT NULL,
                    latency_ms INTEGER NOT NULL,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
            """)

            # Create indexes
            await conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_chunks_module_slug
                ON chapter_chunks(module_slug)
            """)
            await conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_chunks_chapter_slug
                ON chapter_chunks(chapter_slug)
            """)
            await conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_chunks_source_path
                ON chapter_chunks(source_path)
            """)
            await conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_sessions_created_at
                ON chat_sessions(created_at)
            """)

            logger.info("Database tables created successfully")

    async def save_chunk(self, chunk: ChapterChunk) -> None:
        """Save a chapter chunk to the database."""
        async with self.get_connection() as conn:
            await conn.execute(
                """
                INSERT INTO chapter_chunks
                (id, module_name, module_slug, chapter_name, chapter_slug,
                 source_path, content_hash, content_text, chunk_index, created_at, updated_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10, $11)
                ON CONFLICT (content_hash, chunk_index) DO NOTHING
                """,
                chunk.id,
                chunk.module_name,
                chunk.module_slug,
                chunk.chapter_name,
                chunk.chapter_slug,
                chunk.source_path,
                chunk.content_hash,
                chunk.content_text,
                chunk.chunk_index,
                chunk.created_at,
                chunk.updated_at,
            )

    async def save_ingestion_job(self, job: IngestionJob) -> None:
        """Save an ingestion job record."""
        async with self.get_connection() as conn:
            await conn.execute(
                """
                INSERT INTO ingestion_jobs
                (id, status, files_processed, chunks_created, embeddings_created,
                 errors, started_at, completed_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
                """,
                job.id,
                job.status.value,
                job.files_processed,
                job.chunks_created,
                job.embeddings_created,
                json.dumps(job.errors) if isinstance(job.errors, list) else job.errors,
                job.started_at,
                job.completed_at,
            )

    async def update_ingestion_job(self, job: IngestionJob) -> None:
        """Update an existing ingestion job."""
        async with self.get_connection() as conn:
            await conn.execute(
                """
                UPDATE ingestion_jobs
                SET status = $2, files_processed = $3, chunks_created = $4,
                    embeddings_created = $5, errors = $6, completed_at = $7
                WHERE id = $1
                """,
                job.id,
                job.status.value,
                job.files_processed,
                job.chunks_created,
                job.embeddings_created,
                json.dumps(job.errors) if isinstance(job.errors, list) else job.errors,
                job.completed_at,
            )

    async def save_chat_session(self, session: ChatSession) -> None:
        """Save a chat session record."""
        async with self.get_connection() as conn:
            await conn.execute(
                """
                INSERT INTO chat_sessions
                (id, query, response, mode, retrieved_chunks, sources, latency_ms, created_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8)
                """,
                session.id,
                session.query,
                session.response,
                session.mode.value,
                session.retrieved_chunks,
                json.dumps(session.sources) if isinstance(session.sources, list) else session.sources,
                session.latency_ms,
                session.created_at,
            )

    async def get_chunks_count(self) -> int:
        """Get the total number of indexed chunks."""
        async with self.get_connection() as conn:
            return await conn.fetchval("SELECT COUNT(*) FROM chapter_chunks")


# Global database instance
db = PostgresDatabase()


async def get_db() -> PostgresDatabase:
    """Get the database instance."""
    return db
