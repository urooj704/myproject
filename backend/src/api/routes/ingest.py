"""Ingestion endpoint.

Handles content ingestion from Docusaurus documentation.
"""
import logging
import time
from datetime import datetime
from pathlib import Path
from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException

from src.db.postgres import PostgresDatabase, get_db
from src.ingestion.chunking import create_chunks, default_chunker
from src.ingestion.docusaurus import get_docs_path, walk_docusaurus_content
from src.ingestion.parser import compute_content_hash, parse_markdown_file
from src.models.entities import ChapterChunk, IngestionJob, IngestionStatus
from src.models.schemas import IngestionError, IngestionResponse
from src.services.embedding import EmbeddingService, get_embedding_service
from src.services.qdrant import QdrantService, get_qdrant_service
from src.utils.errors import handle_exception, IngestionError as IngestionErrorEx

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Ingestion"])


@router.post("/ingest", response_model=IngestionResponse)
async def ingest_content(
    db: PostgresDatabase = Depends(get_db),
    embedding: EmbeddingService = Depends(get_embedding_service),
    qdrant: QdrantService = Depends(get_qdrant_service),
) -> IngestionResponse:
    """Ingest Docusaurus documentation content.

    Parses all markdown files from the docs directory, creates chunks,
    generates embeddings, and stores them in Qdrant and PostgreSQL.

    Returns:
        IngestionResponse with statistics about the ingestion process.
    """
    start_time = time.perf_counter()
    job_id = uuid4()
    job = IngestionJob(id=job_id, status=IngestionStatus.IN_PROGRESS)
    errors: list[dict] = []
    files_processed = 0
    chunks_created = 0
    embeddings_created = 0

    try:
        # Save initial job record
        await db.save_ingestion_job(job)

        # Get docs path
        docs_path = get_docs_path()
        if not docs_path.exists():
            raise HTTPException(
                status_code=400,
                detail=f"Docs directory not found: {docs_path}",
            )

        logger.info(f"Starting ingestion from {docs_path}")

        # Walk all content
        for content_info in walk_docusaurus_content(docs_path):
            file_path = content_info["file_path"]
            files_processed += 1

            try:
                # Parse markdown
                title, content, metadata = parse_markdown_file(file_path)
                content_hash = compute_content_hash(content)

                # Create chunks
                chunks = create_chunks(
                    content=content,
                    module_name=content_info["module_name"],
                    module_slug=content_info["module_slug"],
                    chapter_name=content_info["chapter_name"],
                    chapter_slug=content_info["chapter_slug"],
                    source_path=content_info["source_path"],
                    content_hash=content_hash,
                    chunking_strategy=default_chunker,
                )

                # Create ChapterChunk entities
                chunk_entities = []
                for chunk_data in chunks:
                    chunk = ChapterChunk(
                        module_name=chunk_data["module_name"],
                        module_slug=chunk_data["module_slug"],
                        chapter_name=chunk_data["chapter_name"],
                        chapter_slug=chunk_data["chapter_slug"],
                        source_path=chunk_data["source_path"],
                        content_hash=chunk_data["content_hash"],
                        content_text=chunk_data["content_text"],
                        chunk_index=chunk_data["chunk_index"],
                    )
                    chunk_entities.append(chunk)

                # Generate embeddings
                texts = [c.content_text for c in chunk_entities]
                embeddings = await embedding.embed_texts(texts)

                # Store in PostgreSQL
                for chunk in chunk_entities:
                    await db.save_chunk(chunk)

                # Store embeddings in Qdrant
                await qdrant.upsert_chunks(chunk_entities, embeddings)

                chunks_created += len(chunk_entities)
                embeddings_created += len(embeddings)

            except Exception as e:
                logger.error(f"Failed to process {file_path}: {e}")
                errors.append({
                    "file": str(file_path),
                    "message": str(e),
                })

        # Update job status
        job.status = IngestionStatus.COMPLETED
        job.files_processed = files_processed
        job.chunks_created = chunks_created
        job.embeddings_created = embeddings_created
        job.errors = errors
        job.completed_at = datetime.utcnow()
        await db.update_ingestion_job(job)

        duration = time.perf_counter() - start_time

        logger.info(
            f"Ingestion complete: {files_processed} files, "
            f"{chunks_created} chunks, {embeddings_created} embeddings"
        )

        return IngestionResponse(
            status="completed" if len(errors) == 0 else "partial",
            files_processed=files_processed,
            chunks_created=chunks_created,
            embeddings_created=embeddings_created,
            duration_seconds=round(duration, 2),
            errors=[IngestionError(**e) for e in errors],
        )

    except Exception as e:
        logger.error(f"Ingestion failed: {e}")
        job.status = IngestionStatus.FAILED
        job.completed_at = datetime.utcnow()
        await db.update_ingestion_job(job)

        error_response = handle_exception(e)
        raise HTTPException(status_code=500, detail=error_response)
