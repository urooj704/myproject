"""Markdown parsing and cleaning utilities.

Parses Docusaurus markdown files and extracts clean text content.
"""
import hashlib
import logging
import re
from pathlib import Path
from typing import List, Optional, Tuple

import frontmatter

logger = logging.getLogger(__name__)


def clean_markdown_content(content: str) -> str:
    """Clean and normalize markdown content.

    Args:
        raw_content: Raw markdown content from file.

    Returns:
        Cleaned text content.
    """
    # Remove frontmatter if present
    content = re.sub(r"^---\n.*?---\n", "", content, flags=re.DOTALL)

    # Remove Docusaurus-specific directives
    content = re.sub(r":::.*?:::", "", content, flags=re.DOTALL)  # Admonitions
    content = re.sub(r":::tip.*?:::", "", content, flags=re.DOTALL)
    content = re.sub(r":::note.*?:::", "", content, flags=re.DOTALL)
    content = re.sub(r":::warning.*?:::", "", content, flags=re.DOTALL)
    content = re.sub(r":::danger.*?:::", "", content, flags=re.DOTALL)

    # Remove MDX imports/exports
    content = re.sub(r"^import.*$", "", content, flags=re.MULTILINE)

    # Remove code block language markers
    content = re.sub(r"```\w*\n", "```\n", content)

    # Remove horizontal rules
    content = re.sub(r"^[-*_]{3,}$", "", content, flags=re.MULTILINE)

    # Normalize whitespace
    content = re.sub(r"[ \t]+", " ", content)  # Multiple spaces to single
    content = re.sub(r"\n{3,}", "\n\n", content)  # Multiple newlines to double

    # Remove remaining HTML tags
    content = re.sub(r"<[^>]+>", "", content)

    # Strip leading/trailing whitespace from each line
    lines = [line.strip() for line in content.split("\n")]
    content = "\n".join(line for line in lines if line)

    return content.strip()


def extract_title_from_content(content: str, filename: str = "") -> str:
    """Extract title from markdown content or filename.

    Args:
        content: Markdown content.
        filename: Fallback filename.

    Returns:
        Extracted title.
    """
    # Try to get title from first heading
    match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
    if match:
        return match.group(1).strip()

    # Try to get from frontmatter
    try:
        metadata, _ = frontmatter.parse(content)
        if "title" in metadata:
            return str(metadata["title"])
    except Exception:
        pass

    # Fallback to filename
    if filename:
        return Path(filename).stem.replace("-", " ").replace("_", " ").title()

    return "Untitled"


def parse_markdown_file(file_path: Path) -> Tuple[str, str, dict]:
    """Parse a markdown file and extract metadata.

    Args:
        file_path: Path to the markdown file.

    Returns:
        Tuple of (title, cleaned_content, metadata dict).
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Parse frontmatter
        metadata, body = frontmatter.parse(content)

        # Extract title
        title = extract_title_from_content(body, file_path.name)

        # Clean content
        cleaned_content = clean_markdown_content(body)

        return title, cleaned_content, dict(metadata)

    except Exception as e:
        logger.error(f"Failed to parse {file_path}: {e}")
        raise


def compute_content_hash(content: str) -> str:
    """Compute SHA-256 hash of content for deduplication.

    Args:
        content: Text content.

    Returns:
        Hexadecimal hash string.
    """
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def split_into_sentences(text: str) -> List[str]:
    """Split text into sentences for chunking.

    Args:
        text: Text to split.

    Returns:
        List of sentences.
    """
    # Split on sentence-ending punctuation
    sentences = re.split(r"(?<=[.!?])\s+", text)
    return [s.strip() for s in sentences if s.strip()]


def split_into_paragraphs(text: str) -> List[str]:
    """Split text into paragraphs.

    Args:
        text: Text to split.

    Returns:
        List of paragraphs.
    """
    paragraphs = text.split("\n\n")
    return [p.strip() for p in paragraphs if p.strip()]
