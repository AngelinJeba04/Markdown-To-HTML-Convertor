"""Utility helpers for file handling and document metadata."""

from __future__ import annotations

import html
import re
from pathlib import Path

from .errors import InputValidationError, OutputWriteError

SUPPORTED_MARKDOWN_EXTENSIONS = {".md", ".markdown"}


def validate_input_path(path_value: str | Path) -> Path:
    """Validate the input path and return it as a Path object."""

    path = Path(path_value)

    if not path.exists():
        raise InputValidationError(f"Input file not found: {path}")

    if not path.is_file():
        raise InputValidationError(f"Input path is not a file: {path}")

    if path.suffix.lower() not in SUPPORTED_MARKDOWN_EXTENSIONS:
        raise InputValidationError(
            f"Unsupported file type '{path.suffix}'. Use a Markdown file such as .md."
        )

    return path


def read_text_file(path: Path) -> str:
    """Read text from a file using UTF-8 encoding."""

    try:
        return path.read_text(encoding="utf-8")
    except PermissionError as exc:
        raise InputValidationError(f"Permission denied while reading: {path}") from exc


def derive_output_path(input_path: Path, output_value: str | Path | None = None) -> Path:
    """Resolve the HTML output path."""

    if output_value is None:
        return input_path.with_suffix(".html")
    return Path(output_value)


def write_text_file(path: Path, content: str, overwrite: bool = False) -> None:
    """Write text to a file, creating parent directories as needed."""

    if path.exists() and not overwrite:
        raise OutputWriteError(
            f"Output file already exists: {path}. Use --overwrite to replace it."
        )

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    except PermissionError as exc:
        raise OutputWriteError(f"Permission denied while writing: {path}") from exc


def derive_document_title(markdown_text: str, fallback_name: str) -> str:
    """Extract a document title from the first Markdown heading if possible."""

    for line in markdown_text.splitlines():
        match = re.match(r"^#\s+(.+)$", line.strip())
        if match:
            return html.unescape(match.group(1).strip())

    cleaned = fallback_name.replace("_", " ").replace("-", " ").strip()
    return cleaned.title() if cleaned else "Markdown Document"