"""Command-line interface for the Markdown to HTML converter."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from . import __version__
from .converter import build_html_document
from .errors import MarkdownConverterError
from .utils import derive_output_path, read_text_file, validate_input_path, write_text_file


def build_parser() -> argparse.ArgumentParser:
    """Create the CLI argument parser."""

    parser = argparse.ArgumentParser(
        prog="markdown-html-converter",
        description="Convert a Markdown file into a formatted HTML5 document.",
    )
    parser.add_argument("-i", "--input", required=False, help="Path to the input Markdown file")
    parser.add_argument("-o", "--output", help="Path to the HTML output file")
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Print the generated HTML to standard output",
    )
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Overwrite an existing output file without prompting",
    )
    parser.add_argument("--version", action="version", version=f"Markdown to HTML Converter {__version__}")
    return parser


def confirm_overwrite(path: Path) -> bool:
    """Ask the user to confirm overwriting an existing file."""

    if not path.exists():
        return True

    if not sys.stdin.isatty():
        return False

    answer = input(f"Output file already exists: {path}. Overwrite? [y/N]: ").strip().lower()
    return answer in {"y", "yes"}


def run(argv: list[str] | None = None) -> int:
    """Run the CLI and return an exit code."""

    parser = build_parser()
    args = parser.parse_args(argv)

    if not args.input:
        parser.print_help(sys.stderr)
        return 1

    try:
        input_path = validate_input_path(args.input)
        markdown_text = read_text_file(input_path)
        html_document = build_html_document(markdown_text, input_path.stem)

        output_path = derive_output_path(input_path, args.output)
        if output_path.exists() and not args.overwrite:
            if not confirm_overwrite(output_path):
                print("Conversion cancelled.", file=sys.stderr)
                return 1

        write_text_file(output_path, html_document, overwrite=True)

        if args.preview:
            print(html_document, end="")

        print(f"Converted {input_path} -> {output_path}")
        return 0
    except MarkdownConverterError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


def main() -> None:
    """Entry point used by python -m markdown_html_converter."""

    raise SystemExit(run())