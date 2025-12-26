"""Text chunking utilities.

Splits content into appropriately-sized chunks for embedding.
"""
import logging
from typing import List

from src.ingestion.parser import split_into_paragraphs, split_into_sentences

logger = logging.getLogger(__name__)


class ChunkingStrategy:
    """Base class for text chunking strategies."""

    def chunk(self, text: str, chunk_index: int = 0) -> List[str]:
        """Split text into chunks.

        Args:
            text: Text to chunk.
            chunk_index: Starting index for chunk numbering.

        Returns:
            List of text chunks.
        """
        raise NotImplementedError


class ParagraphChunkingStrategy(ChunkingStrategy):
    """Chunks text by paragraphs with optional merging."""

    def __init__(
        self,
        max_tokens: int = 1000,
        overlap_tokens: int = 100,
        merge_short: bool = True,
        min_paragraph_length: int = 50,
    ):
        self.max_tokens = max_tokens
        self.overlap_tokens = overlap_tokens
        self.merge_short = merge_short
        self.min_paragraph_length = min_paragraph_length

    def chunk(self, text: str, chunk_index: int = 0) -> List[str]:
        """Chunk text by paragraphs."""
        paragraphs = split_into_paragraphs(text)
        chunks = []
        current_chunk = ""
        current_size = 0

        for para in paragraphs:
            para_size = len(para.split())

            # Skip very short paragraphs if configured
            if para_size < self.min_paragraph_length // 5 and self.merge_short:
                if current_chunk:
                    current_chunk += " " + para
                continue

            # Check if adding this paragraph would exceed max size
            if current_size + para_size > self.max_tokens and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = para
                current_size = para_size
            else:
                if current_chunk:
                    current_chunk += "\n\n" + para
                else:
                    current_chunk = para
                current_size += para_size

        # Add remaining chunk
        if current_chunk:
            chunks.append(current_chunk.strip())

        # Add chunk indices
        return [
            chunk for i, chunk in enumerate(chunks) if chunk.strip()
        ]


class SentenceChunkingStrategy(ChunkingStrategy):
    """Chunks text by sentences with token limit."""

    def __init__(
        self,
        max_tokens: int = 500,
        overlap_sentences: int = 2,
    ):
        self.max_tokens = max_tokens
        self.overlap_sentences = overlap_sentences

    def _estimate_tokens(self, text: str) -> int:
        """Rough token estimation (1 token ≈ 4 characters)."""
        return len(text) // 4

    def chunk(self, text: str, chunk_index: int = 0) -> List[str]:
        """Chunk text by sentences."""
        sentences = split_into_sentences(text)
        chunks = []
        current_chunk = []
        current_size = 0

        for i, sentence in enumerate(sentences):
            sentence_tokens = self._estimate_tokens(sentence)

            # Check if adding would exceed limit
            if current_size + sentence_tokens > self.max_tokens and current_chunk:
                chunks.append(" ".join(current_chunk))

                # Add overlap
                if self.overlap_sentences > 0 and i >= self.overlap_sentences:
                    overlap_start = max(0, i - self.overlap_sentences)
                    current_chunk = sentences[overlap_start:i]
                    current_size = sum(
                        self._estimate_tokens(s) for s in current_chunk
                    )
                else:
                    current_chunk = []
                    current_size = 0

            current_chunk.append(sentence)
            current_size += sentence_tokens

        # Add remaining chunk
        if current_chunk:
            chunks.append(" ".join(current_chunk))

        return [chunk for chunk in chunks if chunk.strip()]


class HybridChunkingStrategy(ChunkingStrategy):
    """Hybrid approach: split by paragraphs, then by sentence if too long."""

    def __init__(
        self,
        max_tokens: int = 1000,
        overlap_tokens: int = 100,
        paragraph_strategy: bool = True,
    ):
        self.max_tokens = max_tokens
        self.overlap_tokens = overlap_tokens
        self.paragraph_strategy = paragraph_strategy

    def chunk(self, text: str, chunk_index: int = 0) -> List[str]:
        """Hybrid chunking approach."""
        # First try paragraph-level chunking
        if self.paragraph_strategy:
            para_strategy = ParagraphChunkingStrategy(
                max_tokens=self.max_tokens,
                overlap_tokens=self.overlap_tokens,
                merge_short=True,
            )
            para_chunks = para_strategy.chunk(text)

            # Check each chunk, split if too large
            final_chunks = []
            sentence_strategy = SentenceChunkingStrategy(
                max_tokens=self.max_tokens // 2
            )

            for chunk in para_chunks:
                if self._estimate_tokens(chunk) <= self.max_tokens:
                    final_chunks.append(chunk)
                else:
                    # Split large paragraph chunks
                    sent_chunks = sentence_strategy.chunk(chunk)
                    final_chunks.extend(sent_chunks)

            return final_chunks
        else:
            # Use sentence-based chunking
            strategy = SentenceChunkingStrategy(max_tokens=self.max_tokens)
            return strategy.chunk(text)

    def _estimate_tokens(self, text: str) -> int:
        """Rough token estimation."""
        return len(text) // 4


# Default chunking strategy
default_chunker = HybridChunkingStrategy(
    max_tokens=1000,
    overlap_tokens=100,
    paragraph_strategy=True,
)


def create_chunks(
    content: str,
    module_name: str,
    module_slug: str,
    chapter_name: str,
    chapter_slug: str,
    source_path: str,
    content_hash: str,
    chunking_strategy: ChunkingStrategy = None,
) -> List[dict]:
    """Create chunk dictionaries from content.

    Args:
        content: Chapter content text.
        module_name: Human-readable module name.
        module_slug: URL-safe module slug.
        chapter_name: Human-readable chapter name.
        chapter_slug: URL-safe chapter slug.
        source_path: Path to source file.
        content_hash: Hash of original content.
        chunking_strategy: Chunking strategy to use.

    Returns:
        List of chunk dictionaries ready for embedding.
    """
    strategy = chunking_strategy or default_chunker
    texts = strategy.chunk(content)

    chunks = []
    for i, text in enumerate(texts):
        chunk = {
            "module_name": module_name,
            "module_slug": module_slug,
            "chapter_name": chapter_name,
            "chapter_slug": chapter_slug,
            "source_path": source_path,
            "content_hash": content_hash,
            "content_text": text,
            "chunk_index": i,
        }
        chunks.append(chunk)

    logger.info(f"Created {len(chunks)} chunks from chapter")
    return chunks
