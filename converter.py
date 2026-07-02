"""HTML document assembly helpers."""

from __future__ import annotations

import html
import textwrap

from .parser import markdown_to_html_fragment
from .utils import derive_document_title

DEFAULT_STYLESHEET = textwrap.dedent(
    """
    :root {
      color-scheme: light;
      --background: #f6f7fb;
      --surface: #ffffff;
      --text: #1f2937;
      --muted: #5b6472;
      --accent: #0f62fe;
      --accent-soft: rgba(15, 98, 254, 0.12);
      --border: #d9dee7;
      --code-bg: #111827;
      --code-text: #f9fafb;
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      padding: 0;
      background:
        radial-gradient(circle at top left, rgba(15, 98, 254, 0.12), transparent 32%),
        linear-gradient(180deg, #f7f8fc 0%, #eef2f8 100%);
      color: var(--text);
      font-family: Inter, "Segoe UI", Roboto, Arial, sans-serif;
      line-height: 1.7;
    }

    main.page {
      max-width: 980px;
      margin: 0 auto;
      padding: 48px 20px 72px;
    }

    article.document {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 18px;
      box-shadow: 0 18px 60px rgba(15, 23, 42, 0.08);
      padding: 32px 34px;
    }

    h1, h2, h3, h4, h5, h6 {
      line-height: 1.2;
      margin-top: 1.4em;
      margin-bottom: 0.55em;
    }

    h1 {
      font-size: 2.3rem;
      margin-top: 0;
    }

    h2 {
      font-size: 1.7rem;
      border-bottom: 1px solid var(--border);
      padding-bottom: 0.35rem;
    }

    p, ul, ol, blockquote, pre, table, hr {
      margin-top: 0;
      margin-bottom: 1rem;
    }

    a {
      color: var(--accent);
      text-decoration-thickness: 2px;
      text-underline-offset: 2px;
    }

    a:hover {
      text-decoration: underline;
    }

    strong {
      font-weight: 700;
    }

    em {
      color: inherit;
    }

    code {
      background: var(--accent-soft);
      border-radius: 6px;
      padding: 0.15rem 0.35rem;
      font-size: 0.95em;
    }

    pre {
      background: var(--code-bg);
      color: var(--code-text);
      border-radius: 14px;
      overflow-x: auto;
      padding: 18px 20px;
    }

    pre code {
      background: transparent;
      color: inherit;
      padding: 0;
      border-radius: 0;
      font-size: 0.95rem;
    }

    blockquote {
      border-left: 4px solid var(--accent);
      background: #f3f7ff;
      color: var(--muted);
      padding: 0.8rem 1rem;
      border-radius: 0 12px 12px 0;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      overflow: hidden;
      border-radius: 12px;
    }

    th, td {
      border: 1px solid var(--border);
      padding: 0.7rem 0.85rem;
      text-align: left;
      vertical-align: top;
    }

    th {
      background: #f2f5fb;
    }

    hr {
      border: 0;
      border-top: 1px solid var(--border);
    }

    img {
      max-width: 100%;
      height: auto;
      border-radius: 12px;
      border: 1px solid var(--border);
    }

    ul, ol {
      padding-left: 1.4rem;
    }
    """
).strip()


def indent_block(text: str, spaces: int) -> str:
    """Indent a multiline block while preserving empty lines."""

    prefix = " " * spaces
    return "\n".join(f"{prefix}{line}" if line else "" for line in text.splitlines())


def build_html_document(markdown_text: str, source_name: str) -> str:
    """Convert Markdown text into a complete HTML5 document."""

    title = html.escape(derive_document_title(markdown_text, source_name), quote=False)
    fragment = markdown_to_html_fragment(markdown_text)
    body_fragment = indent_block(fragment, 6)
    stylesheet = indent_block(DEFAULT_STYLESHEET, 4)

    return textwrap.dedent(
        f"""
        <!doctype html>
        <html lang="en">
        <head>
          <meta charset="utf-8">
          <meta name="viewport" content="width=device-width, initial-scale=1">
          <title>{title}</title>
          <style>
        {stylesheet}
          </style>
        </head>
        <body>
          <main class="page">
            <article class="document">
        {body_fragment}
            </article>
          </main>
        </body>
        </html>
        """
    ).strip() + "\n"
