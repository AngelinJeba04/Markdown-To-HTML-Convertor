"""Tests for Markdown parsing and HTML conversion."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from markdown_html_converter.converter import build_html_document
from markdown_html_converter.errors import EmptyMarkdownError, InputValidationError, MarkdownSyntaxError
from markdown_html_converter.parser import markdown_to_html_fragment, validate_markdown
from markdown_html_converter.utils import validate_input_path


class ConverterTests(unittest.TestCase):
    def test_headings_are_rendered(self) -> None:
        html_output = build_html_document("# Title\n\n## Subtitle", "example")

        self.assertIn("<h1>Title</h1>", html_output)
        self.assertIn("<h2>Subtitle</h2>", html_output)

    def test_formatting_is_rendered(self) -> None:
        fragment = markdown_to_html_fragment("**bold** *italic* ***both*** `code`")

        self.assertIn("<strong>bold</strong>", fragment)
        self.assertIn("<em>italic</em>", fragment)
        self.assertIn("<strong><em>both</em></strong>", fragment)
        self.assertIn("<code>code</code>", fragment)

    def test_lists_are_rendered(self) -> None:
        fragment = markdown_to_html_fragment("1. One\n2. Two\n\n- Alpha\n- Beta")

        self.assertIn("<ol>", fragment)
        self.assertIn("<ul>", fragment)
        self.assertIn("<li>One</li>", fragment)
        self.assertIn("<li>Alpha</li>", fragment)

    def test_links_and_images_are_rendered(self) -> None:
        fragment = markdown_to_html_fragment(
            "[Example](https://example.com)\n\n![Alt text](https://example.com/image.png)"
        )

        self.assertIn('<a href="https://example.com">Example</a>', fragment)
        self.assertIn('<img alt="Alt text" src="https://example.com/image.png"', fragment)

    def test_code_blocks_are_rendered(self) -> None:
        fragment = markdown_to_html_fragment("```python\nprint('hello')\n```")

        self.assertIn('<pre><code class="language-python">', fragment)
        self.assertIn("print('hello')", fragment)

    def test_tables_are_rendered(self) -> None:
        fragment = markdown_to_html_fragment("| A | B |\n| --- | --- |\n| 1 | 2 |")

        self.assertIn("<table>", fragment)
        self.assertIn("<th>A</th>", fragment)
        self.assertIn("<td>2</td>", fragment)

    def test_empty_markdown_is_rejected(self) -> None:
        with self.assertRaises(EmptyMarkdownError):
            validate_markdown("\n\n")

    def test_malformed_fenced_code_block_is_rejected(self) -> None:
        with self.assertRaises(MarkdownSyntaxError):
            validate_markdown("```python\nprint('oops')\n")

    def test_invalid_input_path_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "notes.txt"
            file_path.write_text("hello", encoding="utf-8")

            with self.assertRaises(InputValidationError):
                validate_input_path(file_path)