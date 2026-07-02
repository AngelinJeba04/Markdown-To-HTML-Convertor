"""Markdown parsing and validation helpers."""

from __future__ import annotations

import re

import markdown

from .errors import EmptyMarkdownError, MarkdownSyntaxError

MARKDOWN_EXTENSIONS = ["extra", "tables", "fenced_code", "sane_lists", "nl2br"]


def validate_markdown(markdown_text: str) -> None:
    """Perform lightweight validation before rendering Markdown."""

    if not markdown_text.strip():
        raise EmptyMarkdownError("The Markdown file is empty.")

    fence_counts = {"```": 0, "~~~": 0}

    for line in markdown_text.splitlines():
        stripped = line.strip()
        for fence in fence_counts:
            if re.match(rf"^{re.escape(fence)}", stripped):
                fence_counts[fence] += 1

    for fence, count in fence_counts.items():
        if count % 2 != 0:
            raise MarkdownSyntaxError(f"Unclosed fenced code block detected using {fence!r}.")


def markdown_to_html_fragment(markdown_text: str) -> str:
    """Convert Markdown text into an HTML fragment."""

    validate_markdown(markdown_text)
    return markdown.markdown(
        markdown_text,
        extensions=MARKDOWN_EXTENSIONS,
        output_format="html5",
    )