"""Docusaurus directory traversal utilities.

Discovers and walks Docusaurus module/chapter structure.
"""
import logging
from pathlib import Path
from typing import Generator, List, Optional

logger = logging.getLogger(__name__)


def find_docusaurus_root(start_path: Path) -> Optional[Path]:
    """Find the Docusaurus documentation root directory.

    Args:
        start_path: Starting path to search from.

    Returns:
        Path to Docusaurus root or None.
    """
    current = Path(start_path).resolve()
    for _ in range(10):  # Limit search depth
        # Check for Docusaurus indicators
        if (current / "docusaurus.config.js").exists():
            return current
        if (current / "docs").exists() and (current / "sidebars.js").exists():
            return current
        parent = current.parent
        if parent == current:
            break
        current = parent
    return None


def discover_modules(docs_path: Path) -> List[Path]:
    """Discover module directories in the docs folder.

    Args:
        docs_path: Path to the docs directory.

    Returns:
        List of module directory paths.
    """
    modules = []
    if not docs_path.exists():
        return modules

    for item in sorted(docs_path.iterdir()):
        if item.is_dir() and item.name.startswith("module-"):
            modules.append(item)
            logger.info(f"Discovered module: {item.name}")

    return modules


def discover_chapters(module_path: Path) -> List[Path]:
    """Discover chapter markdown files in a module directory.

    Args:
        module_path: Path to a module directory.

    Returns:
        List of chapter markdown file paths.
    """
    chapters = []
    if not module_path.exists():
        return chapters

    for item in sorted(module_path.iterdir()):
        if item.is_file() and item.suffix == ".md":
            chapters.append(item)
            logger.debug(f"Discovered chapter: {item.name}")

    return chapters


def extract_module_info(module_path: Path) -> dict:
    """Extract module metadata from directory name.

    Args:
        module_path: Path to module directory.

    Returns:
        Dictionary with module_name and module_slug.
    """
    name = module_path.name
    # Parse module name from directory
    # e.g., "module-01-python-ai-ros2" -> "Module 1: Python AI Integration with ROS 2"
    slug = name

    # Try to read README for module name
    readme_path = module_path / "README.md"
    module_name = None
    if readme_path.exists():
        try:
            with open(readme_path, "r", encoding="utf-8") as f:
                content = f.read()
            # Try to extract title from first heading
            import re
            match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
            if match:
                module_name = match.group(1).strip()
        except Exception:
            pass

    if not module_name:
        # Build from slug
        parts = slug.replace("module-", "").split("-")
        if len(parts) >= 2:
            number = parts[0]
            title_parts = parts[1:]
            # Convert slug to title case
            title = " ".join(p.capitalize() for p in title_parts)
            module_name = f"Module {number}: {title}"
        else:
            module_name = slug.replace("-", " ").title()

    return {
        "module_name": module_name,
        "module_slug": slug,
    }


def extract_chapter_info(chapter_path: Path) -> dict:
    """Extract chapter metadata from filename.

    Args:
        chapter_path: Path to chapter markdown file.

    Returns:
        Dictionary with chapter_name and chapter_slug.
    """
    name = chapter_path.name
    slug = name.replace(".md", "")

    # Try to read first heading
    try:
        with open(chapter_path, "r", encoding="utf-8") as f:
            content = f.read()
        import re
        match = re.search(r"^#\s+(.+)$", content, re.MULTILINE)
        if match:
            chapter_name = match.group(1).strip()
            return {
                "chapter_name": chapter_name,
                "chapter_slug": slug,
            }
    except Exception:
        pass

    # Fallback to filename
    chapter_name = slug.replace("-", " ").replace("_", " ").title()

    return {
        "chapter_name": chapter_name,
        "chapter_slug": slug,
    }


def walk_docusaurus_content(
    docs_path: Path,
) -> Generator[dict, None, None]:
    """Walk all content in a Docusaurus docs directory.

    Args:
        docs_path: Path to the docs directory.

    Yields:
        Dictionary for each chapter with module and chapter info.
    """
    modules = discover_modules(docs_path)

    for module_path in modules:
        module_info = extract_module_info(module_path)
        chapters = discover_chapters(module_path)

        for chapter_path in chapters:
            chapter_info = extract_chapter_info(chapter_path)
            yield {
                "module_name": module_info["module_name"],
                "module_slug": module_info["module_slug"],
                "chapter_name": chapter_info["chapter_name"],
                "chapter_slug": chapter_info["chapter_slug"],
                "source_path": str(chapter_path),
                "file_path": chapter_path,
            }


def get_docs_path() -> Path:
    """Get the path to the Docusaurus docs directory.

    Returns:
        Path to docs directory.
    """
    # Check environment variable
    import os
    docs_env = os.environ.get("DOCS_PATH")
    if docs_env:
        return Path(docs_env)

    # Default - look for docs/modules relative to project root
    # Project structure: book/backend and book/docs/modules
    backend_path = Path(__file__).resolve().parent.parent.parent  # backend/
    project_root = backend_path.parent  # book/

    # The docs content is in docs/modules (where module-* directories are)
    docs_path = project_root / "docs" / "modules"
    if docs_path.exists():
        return docs_path

    # Fallback to docs
    return project_root / "docs"
