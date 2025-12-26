"""Selection-constrained chat endpoint.

Answers questions about selected text without global retrieval.
"""
import logging
import time
import uuid
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import JSONResponse

from src.db.postgres import PostgresDatabase, get_db
from src.models.entities import ChatMode, ChatSession
from src.models.schemas import ChatResponse, ErrorResponse, SelectionChatRequest
from src.services.rag_service import RAGService, get_rag_service
from src.utils.errors import ChatError, handle_exception

logger = logging.getLogger(__name__)

router = APIRouter(tags=["Chat"])


@router.post(
    "/chat/selection",
    response_model=ChatResponse,
    responses={
        400: {"model": ErrorResponse, "description": "Invalid request"},
        500: {"model": ErrorResponse, "description": "Chat generation failed"},
    },
)
async def chat_selection(
    request: SelectionChatRequest,
    db: PostgresDatabase = Depends(get_db),
    rag_service: RAGService = Depends(get_rag_service),
) -> ChatResponse:
    """Answer a question about selected text.

    Uses ONLY the provided selection as context - no global retrieval.
    Useful for asking clarifying questions about specific passages.

    Args:
        request: SelectionChatRequest with selection and query.

    Returns:
        ChatResponse with generated answer.
    """
    request_id = str(uuid.uuid4())
    start_time = time.perf_counter()

    try:
        logger.info(
            f"Processing selection request: query='{request.query[:100]}...'"
        )

        # Validate selection length
        if len(request.selection) < 10:
            raise HTTPException(
                status_code=400,
                detail="Selected text is too short (minimum 10 characters)",
            )

        # Generate response using only selection
        response = await rag_service.chat_selection(
            selection=request.selection,
            query=request.query,
            request_id=request_id,
        )

        # Log session
        duration_ms = int((time.perf_counter() - start_time) * 1000)
        session = ChatSession(
            query=request.query,
            response=response.response,
            mode=ChatMode.SELECTION,
            retrieved_chunks=0,
            sources=[],
            latency_ms=duration_ms,
        )
        await db.save_chat_session(session)

        logger.info(
            f"Selection request completed in {duration_ms}ms"
        )

        return response

    except ChatError as e:
        logger.error(f"Chat error: {e}")
        error_response = handle_exception(e)
        return JSONResponse(
            status_code=500,
            content=error_response,
        )

    except HTTPException:
        raise

    except Exception as e:
        logger.error(f"Unexpected error in selection chat: {e}")
        error_response = handle_exception(e)
        return JSONResponse(
            status_code=500,
            content=error_response,
        )
