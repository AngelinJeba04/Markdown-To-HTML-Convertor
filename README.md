# Markdown to HTML Converter

Professional Python CLI application that converts Markdown files into clean, semantic, standards-compliant HTML5 documents.

## Project Details

- Intern ID: CITS4930
- Full Name: J.Angelin Jeba
- Number of Weeks: 4
- Project Name: Markdown to HTML Converter

## Project Scope

This project converts a single Markdown file into a polished HTML document with readable formatting, safe file handling, and a lightweight embedded stylesheet.

## Features

- Converts headings, bold, italic, bold italic, inline code, code blocks, blockquotes, ordered lists, unordered lists, horizontal rules, hyperlinks, images, tables, line breaks, and paragraphs.
- Generates a complete HTML5 document with `html`, `head`, `meta charset`, `viewport`, `title`, and `body`.
- Supports `--input`, `--output`, `--preview`, `--overwrite`, `--help`, and `--version` CLI options.
- Validates file paths, file types, empty input, malformed fenced code blocks, and write permissions.
- Produces readable, indented HTML with a clean default stylesheet.
- Includes automated unit tests and realistic sample files.

## Installation

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the converter from the project root:

```bash
python -m markdown_html_converter -i samples/input/basic.md -o samples/output/basic.html
```

### Example Commands

```bash
python -m markdown_html_converter --help
python -m markdown_html_converter --version
python -m markdown_html_converter -i samples/input/basic.md --preview
python -m markdown_html_converter -i samples/input/basic.md -o out/basic.html --overwrite
```

## Folder Structure

```text
Markdown To HTML Converter/
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── docs/
├── screenshots/
├── samples/
│   ├── input/
│   └── output/
├── src/
│   └── markdown_html_converter/
└── tests/
```

## Sample Output

The generated HTML includes semantic structure and a built-in stylesheet for readable rendering. See:

- [Sample Markdown](samples/input/basic.md)
- [Generated HTML](samples/output/basic.html)

## Screenshots Section

Add project screenshots to the `screenshots/` folder. Capture the CLI running a conversion, the generated HTML output in a browser, and the sample folder contents.

## Documentation Section

- [Project notes](docs/README.md)
- [Screenshot capture instructions](screenshots/README.md)

## Future Improvements

- Add support for custom themes and external stylesheets.
- Add batch conversion for multiple Markdown files.
- Add YAML front matter parsing for richer document metadata.
- Add syntax highlighting for fenced code blocks.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).