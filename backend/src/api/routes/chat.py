"""Chat endpoint for global book mode.

Answers questions using all indexed modules and chapters.
"""
import logging
import time
import uuid
from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse

from src.db.postgres import PostgresDatabase, get_db
from src.models.entities import ChatMode, ChatSession
from src.models.schemas import ChatRequest, ChatResponse, ErrorResponse
from src.services.rag_service import RAGService, get_rag_service
from src.utils.errors import (
    ChatError,
    handle_exception,
    NoRelevantContentError,
)

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Chat"])


@router.post(
    "/chat",
    response_model=ChatResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid request"},
        500: {"model": ErrorResponse, "description": "Chat generation failed"},
    },
)
async def chat(
    request: ChatRequest,
    db: PostgresDatabase = Depends(get_db),
    rag_service: RAGService = Depends(get_rag_service),
) -> ChatResponse:
    """Answer a question using global book mode.

    Queries all indexed modules and chapters to find relevant content,
    then generates a grounded response.

    Args:
        request: ChatRequest with query and optional max_chunks.

    Returns:
        ChatResponse with generated answer and source citations.
    """
    request_id = str(uuid.uuid4())
    start_time = time.perf_counter()

    try:
        logger.info(f"Processing chat request: {request.query[:100]}...")

        # Generate response
        response = await rag_service.chat(
            query=request.query,
            max_chunks=request.max_chunks,
            request_id=request_id,
        )

        # Log session
        duration_ms = int((time.perf_counter() - start_time) * 1000)
        session = ChatSession(
            query=request.query,
            response=response.response,
            mode=ChatMode.GLOBAL,
            retrieved_chunks=response.retrieved_chunks,
            sources=[s.model_dump() for s in response.sources],
            latency_ms=duration_ms,
        )
        await db.save_chat_session(session)

        logger.info(
            f"Chat request completed in {duration_ms}ms, "
            f"{response.retrieved_chunks} chunks retrieved"
        )

        return response

    except NoRelevantContentError as e:
        logger.warning(f"No relevant content for query: {request.query}")
        # Return a helpful response about no content found
        return ChatResponse(
            response="I don't have information about that in the course modules. You can ask me about topics covered in the Physical AI & Humanoid Robotics course, such as ROS 2, robot kinematics, sensors, VLA systems, or other concepts from the modules.",
            sources=[],
            retrieved_chunks=0,
        )

    except ChatError as e:
        logger.error(f"Chat error: {e}")
        error_response = handle_exception(e)
        return JSONResponse(
            status_code=500,
            content=error_response,
        )

    except Exception as e:
        logger.error(f"Unexpected error in chat: {e}")
        error_response = handle_exception(e)
        return JSONResponse(
            status_code=500,
            content=error_response,
        )
