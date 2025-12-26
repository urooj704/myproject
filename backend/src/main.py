"""RAG Chatbot Backend - Main Application Entry Point.

FastAPI application for RAG-based question answering over Docusaurus documentation.
"""
import logging
import sys
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.routes import chat, health, ingest, selection
from src.config import get_settings, validate_environment
from src.db.postgres import db
from src.services.qdrant import qdrant_service
from src.utils.logging import setup_logging

# Setup logging
setup_logging(debug=False)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup and shutdown."""
    # Startup
    logger.info("Starting RAG Chatbot Backend...")

    try:
        # Validate environment
        validate_environment()
        logger.info("Environment variables validated")

        # Connect to databases
        await db.connect()
        logger.info("Connected to PostgreSQL")

        await db.create_tables()
        logger.info("Database tables ready")

        await qdrant_service.connect()
        logger.info("Connected to Qdrant")

        logger.info("RAG Chatbot Backend started successfully")

        yield

    finally:
        # Shutdown
        logger.info("Shutting down RAG Chatbot Backend...")
        await qdrant_service.disconnect()
        await db.disconnect()
        logger.info("RAG Chatbot Backend stopped")


# Create FastAPI application
app = FastAPI(
    title="RAG Chatbot Backend",
    description="""
    API for the RAG Chatbot that provides question-answering capabilities
    over the Physical AI & Humanoid Robotics course documentation.

    ## Features

    - **Global Book Mode**: Query across all indexed modules and chapters
    - **Selection Mode**: Answer questions about specific selected text
    - **Content Ingestion**: Ingest Docusaurus documentation content
    - **Health Monitoring**: Monitor backend and service health

    ## Response Grounding

    All chatbot responses are grounded exclusively in retrieved content.
    Questions outside the indexed content scope will receive a fallback response.
    """,
    version="1.0.0",
    lifespan=lifespan,
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:3001",
        "http://localhost:3002",
        "http://localhost:3003",
        "http://localhost:8000",
        "https://hackathonbookss.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/v1")
app.include_router(ingest.router, prefix="/api/v1")
app.include_router(chat.router, prefix="/api/v1")
app.include_router(selection.router, prefix="/api/v1")


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint with API information."""
    return {
        "name": "RAG Chatbot Backend",
        "version": "1.0.0",
        "status": "running",
        "docs": "/docs",
    }


def main():
    """Main entry point for running the application."""
    import uvicorn

    settings = get_settings()
    uvicorn.run(
        "src.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.debug,
    )


if __name__ == "__main__":
    main()
