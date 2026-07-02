"""Custom exceptions used by the converter."""


class MarkdownConverterError(Exception):
    """Base class for all converter errors."""


class InputValidationError(MarkdownConverterError):
    """Raised when the input file path or file type is invalid."""


class EmptyMarkdownError(MarkdownConverterError):
    """Raised when the Markdown file does not contain any content."""


class MarkdownSyntaxError(MarkdownConverterError):
    """Raised when the Markdown text is structurally malformed."""


class OutputWriteError(MarkdownConverterError):
    """Raised when the HTML output file cannot be written."""