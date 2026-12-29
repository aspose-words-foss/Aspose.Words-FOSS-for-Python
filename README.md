# Aspose.Words FOSS for Python

[![PyPI version](https://img.shields.io/pypi/v/aspose-words-foss.svg)](https://pypi.org/project/aspose-words-foss/) [![Python versions](https://img.shields.io/pypi/pyversions/aspose-words-foss.svg)](https://pypi.org/project/aspose-words-foss/) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) [![Contributors](https://img.shields.io/github/contributors/aspose-words-foss/Aspose.Words-FOSS-for-Python.svg)](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/graphs/contributors)

[![Aspose.Words FOSS for Python](https://products.aspose.org/media/words/python/banner-readme.png)](https://products.aspose.org/words/python/)

Aspose.Words FOSS for Python is a free, open-source, MIT-licensed Python library for working with
Word documents. It loads DOCX (and its macro/template variants), Flat OPC, DOC and DOT (Word 97-2003),
Markdown, and plain-text files into the Aspose.Words document object model, and saves them as DOCX,
Flat OPC, PDF, Markdown, or plain text — all without Microsoft Word or any COM/Office automation.

The core of the library is a Python port of Aspose.Words FOSS for .NET, so its document model
and API follow the full commercial product,
[Aspose.Words for Python via .NET](https://products.aspose.com/words/python-net/) (`Document`, `SaveFormat`,
`aw.saving.*`, `aw.loading.*`, `NodeType`, …) under the module name `aspose.words_foss`. Only
[part of that API](#api-reference) is available.

> [!IMPORTANT]
> **Improved DOCX support in this release**
>
> This release significantly improves DOCX support, with more accurate interpretation
> of document structure and formatting, improved layout handling, and higher rendering
> fidelity. The codebase has grown severalfold to support these improvements, and
> some operations may take longer than in previous releases.

## Navigation

- [At a Glance](#at-a-glance)
- [Key Capabilities](#key-capabilities)
- [Installation](#installation)
- [Dependencies](#dependencies)
- [Quick Start](#quick-start)
- [Additional Examples](#additional-examples)
- [API Reference](#api-reference)
- [Documentation & Resources](#documentation--resources)
- [Scope and Limitations](#scope-and-limitations)
- [Development and Testing](#development-and-testing)
- [License](#license)

## At a Glance

```mermaid
flowchart TD
  subgraph StartingPoints["Starting Points"]
    direction TB
    i1["DOCX, DOCM, DOTX, DOTM"]
    i2["Flat OPC (Word XML package)"]
    i3["DOC, DOT (Word 97-2003)"]
    i4["Markdown"]
    i5["Plain text"]
  end
  PRODUCT["Aspose.Words FOSS for Python<br/>(Aspose.Words document object model)"]
  subgraph Outputs["Outputs"]
    direction TB
    o1["DOCX, DOCM, DOTX, DOTM"]
    o2["Flat OPC"]
    o3["PDF"]
    o4["Markdown"]
    o5["Plain text"]
  end
  StartingPoints --> PRODUCT --> Outputs
```

## Key Capabilities

- Open any supported input with a single `Document(path_or_stream)` constructor — the format is
  detected from the content, including Markdown and plain text loaded from a stream.
- Work with the Aspose.Words document object model: sections, headers and footers,
  paragraphs, runs, tables, styles, lists, fields, bookmarks, and shapes, with the familiar
  node API (`get_child_nodes`, `NodeType`, `get_text()`, …).
- Read legacy Word 97-2003 documents (DOC and DOT).
- Save DOCX and its variants (DOCM, DOTX, DOTM) and Flat OPC with `OoxmlSaveOptions`: compliance,
  compression level, ZIP64 mode, and pretty-printed XML.
- Export to PDF with a built-in renderer — no external PDF engine. Text is laid out with the fonts
  installed on the machine (with per-character fallback, bidirectional text and Arabic shaping);
  extra font folders can be added with the `AW_FONTS_FOLDERS` environment variable. Fonts are not
  embedded into the PDF yet — see [Scope and Limitations](#scope-and-limitations).
- Export to Markdown with `MarkdownSaveOptions`: headings, emphasis, lists, tables (optionally as
  HTML), links, and images (embedded as base64 or written to a folder).
- Load Markdown with `MarkdownLoadOptions` (`preserve_empty_lines`, `import_underline_formatting`,
  `soft_line_break_character`). Markdown import also supports inline and fenced code,
  embedded base64 images, and hyperlinks that remain clickable when exported to DOCX
  or PDF.
- Markdown images are embedded when they are local files next to the document; images at web
  addresses are not downloaded by default — see [Load Images From Markdown](#load-images-from-markdown).
- Extract plain text with `Document.get_text()`, or save it with `SaveFormat.TEXT`.

## Installation

Install from PyPI:

```bash
pip install aspose-words-foss
```

Or install the latest build directly from GitHub:

```bash
pip install git+https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python.git
```

Requires Python 3.10 or later; runtime dependencies install automatically via pip — see
[Dependencies](#dependencies) below.

**Linux:** the `skia-python` dependency needs the system OpenGL loader libraries `libEGL.so.1`
and `libGL.so.1`. Desktop distributions usually have them; minimal and container images (for
example `python:*-slim`) do not:

```bash
sudo apt-get update && sudo apt-get install -y libegl1 libgl1   # Debian / Ubuntu
sudo dnf install -y libglvnd-egl libglvnd-glx                   # Fedora / RHEL
```

In a container that runs as root, omit `sudo`.

No GPU or display is needed — the libraries only have to be loadable. Without them,
`import aspose.words_foss` raises an `ImportError` that names the packages to install. Windows and
macOS need nothing extra.

Verify the install:

```bash
python -c "import aspose.words_foss as aw; aw.Document(); print('aspose.words_foss OK')"
```

## Dependencies

### Required Package Dependencies

- `skia-python` >=138.0 — graphics and image processing.
- `fpdf2` >=2.8.9, <2.10 — PDF output.
- `fonttools` >=4.51.0 — reading fonts for PDF output.
- `Pillow` >=10.4 — image decoding for PDF output and TIFF images.
- `lxml` >=5.0.0 — XML processing (XPath in fields, Flat OPC).
- `numpy` >=1.24 — TIFF image decoding.
- `olefile` >=0.46 — reading Word 97-2003 `.doc` binary files.
- `cryptography` >=42.0.0, `pycryptodome` >=3.19.0 — encrypted documents and digital signatures.
- `pydantic` >=2.0.0 — the intermediate model used by the PDF and Markdown writers.

### Native and System Requirements

- Python 3.10 or later.
- Linux only: `libEGL.so.1` and `libGL.so.1` (see [Installation](#installation)).

### Development Dependencies

- `pytest` — runs `ApiExamples/` (`uv run pytest ApiExamples`, see [Development and Testing](#development-and-testing)).
- `pdfplumber` — used only by the asserts in `ApiExamples/` that read the saved PDFs; the library itself does not need it.

## Quick Start

Load a document and export it to Markdown:

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")  # or .docm, .dotx, .doc, .dot, .md, .txt, Flat OPC .xml
doc.save("report.md", aw.SaveFormat.MARKDOWN)
```

Export the same document to PDF:

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
doc.save("report.pdf", aw.SaveFormat.PDF)
```

The target format can also be inferred from the file extension: `doc.save("report.pdf")`.

## Additional Examples

### Save With Markdown and PDF Options

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")

md_opts = aw.saving.MarkdownSaveOptions()
md_opts.export_underline_formatting = True
doc.save("report.md", md_opts)

pdf_opts = aw.saving.PdfSaveOptions()
pdf_opts.outline_options.headings_outline_levels = 3  # bookmarks from Heading 1-3
doc.save("report.pdf", pdf_opts)
```

### Extract Plain Text

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
print(doc.get_text())
```

### Walk the Document Model

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
for section in doc.sections:
    for para in section.body.paragraphs:
        print(para.paragraph_format.style_name, para.get_text().strip())

for table in doc.get_child_nodes(aw.NodeType.TABLE, True):
    table = table.as_table()
    print("table:", table.rows.count, "rows")
```

### Convert Several Input Formats to PDF

```python
import aspose.words_foss as aw

for path in ("report.docx", "legacy.doc", "notes.md"):
    doc = aw.Document(path)
    doc.save(f"{path}.pdf", aw.SaveFormat.PDF)
```

### Load From a Stream

The format is detected from the content; `LoadOptions.load_format` can state it explicitly:

```python
import io
import aspose.words_foss as aw

with open("report.docx", "rb") as f:
    doc = aw.Document(io.BytesIO(f.read()))

opts = aw.loading.LoadOptions()
opts.load_format = aw.LoadFormat.DOCX
with open("report.docx", "rb") as stream:
    doc = aw.Document(stream, opts)
```

### Save Markdown in Another Encoding

Markdown is written as UTF-8 without a BOM by default; `encoding` takes an encoding name:

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
md_opts = aw.saving.MarkdownSaveOptions()
md_opts.encoding = "utf-16"  # UTF-16 LE with a BOM
doc.save("report-utf16.md", md_opts)
```

### Pretty-Print DOCX XML

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
ooxml_opts = aw.saving.OoxmlSaveOptions()
ooxml_opts.pretty_format = True
doc.save("report-pretty.docx", ooxml_opts)
```

### Set DOCX Compression Level

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
ooxml_opts = aw.saving.OoxmlSaveOptions()
ooxml_opts.compression_level = aw.saving.CompressionLevel.MAXIMUM
doc.save("report-max-compression.docx", ooxml_opts)
```

### Save as Flat OPC

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
doc.save("report.xml", aw.SaveFormat.FLAT_OPC)
```

### Load Markdown From In-Memory Content

```python
import io
import aspose.words_foss as aw

markdown_bytes = b"# Release Notes\n\nThis build adds **bold** and *italic* support.\n"

load_opts = aw.loading.MarkdownLoadOptions()
doc = aw.Document(io.BytesIO(markdown_bytes), load_opts)
print(doc.get_text())

load_opts.preserve_empty_lines = True
doc = aw.Document(io.BytesIO(b"# Title\n\n\nParagraph after two blank lines.\n"), load_opts)
doc.save("notes.docx", aw.SaveFormat.DOCX)
```

### Load Images From Markdown

An image in Markdown is embedded when its address is a relative path inside the folder of the
document (or inside `LoadOptions.base_uri`, which a document loaded from a stream needs). Saved
back to Markdown, it keeps that relative address, unless `images_folder` or
`export_images_as_base64` is set.

By default, web addresses, absolute paths and paths leading out of that folder are never requested
or read: the image stays a link in DOCX and Markdown and is shown as text in PDF,
clickable for `http` and `https`. To load such images, or to choose which ones to load, set your own
`resource_loading_callback`; it replaces this default for every image:

```python
from pathlib import Path
import aspose.words_foss as aw

class Images(aw.loading.IResourceLoadingCallback):
    def resource_loading(self, args):
        if args.original_uri == "https://example.com/logo.png":
            args.set_data(Path("cache/logo.png").read_bytes())
            return aw.loading.ResourceLoadingAction.USER_PROVIDED  # embedded
        return aw.loading.ResourceLoadingAction.SKIP  # stays a link

load_opts = aw.loading.MarkdownLoadOptions()
load_opts.resource_loading_callback = Images()
doc = aw.Document("report.md", load_opts)
```

Returning `ResourceLoadingAction.DEFAULT` lets the library request the address itself.

### Example Scripts

The scripts in [`ApiExamples/`](ApiExamples/) use the sample files of this repository: clone it and
run them as described in [Development and Testing](#development-and-testing).

| Script | What it shows |
|---|---|
| [convert_document.py](ApiExamples/convert_document.py) | Every input format to Markdown, PDF and text |
| [convert_to_word_formats.py](ApiExamples/convert_to_word_formats.py) | DOC, text and Markdown to DOCX; DOCX to DOCM, DOTX, DOTM and Flat OPC |
| [loading_document.py](ApiExamples/loading_document.py) | Opening a document from a path or a stream, with `LoadOptions` |
| [loading_markdown.py](ApiExamples/loading_markdown.py) | `MarkdownLoadOptions`, round trips, embedded images, clickable links |
| [working_with_document.py](ApiExamples/working_with_document.py) | Document properties, page setup, walking and removing nodes, updating fields |
| [working_with_images.py](ApiExamples/working_with_images.py) | Documents with images to every output format |
| [working_with_markdown_save_options.py](ApiExamples/working_with_markdown_save_options.py) | Encoding, tables as HTML, list and link modes, images folder or base64 |
| [working_with_ooxml_save_options.py](ApiExamples/working_with_ooxml_save_options.py) | Pretty-printed XML, compression, compliance, ZIP64 |
| [working_with_pdf_save_options.py](ApiExamples/working_with_pdf_save_options.py) | PDF version, document title, outline levels |
| [working_with_txt_save_options.py](ApiExamples/working_with_txt_save_options.py) | Plain text from every input format |

## API Reference

`Document` is the primary entry point: construct it from a file path or a binary stream
(optionally with `aw.loading.LoadOptions`), then call `save()` with a file name or stream and a
`SaveFormat` constant or a save-options instance. The library covers part of the
[API of the full product](https://reference.aspose.com/words/python-net/); the names it provides are
listed below.

<details>
<summary>View the Supported Public API Surface</summary>

### `aspose.words_foss`

| Area | Names |
|---|---|
| Document | `Document`, `LoadFormat`, `SaveFormat`, `NodeType` |
| Sections | `Section`, `Body`, `HeaderFooter`, `PageSetup`, `Orientation`, `SectionStart`, `TextColumn` |
| Text | `Paragraph`, `ParagraphFormat`, `ParagraphAlignment`, `Run`, `Font`, `Underline`, `LineSpacingRule`, `HeightRule`, `FrameFormat`, `TabStop`, `TabStopCollection`, `TabAlignment`, `TabLeader` |
| Styles | `Style`, `StyleType`, `StyleIdentifier` |
| Borders and shading | `Border`, `LineStyle`, `Shading` |
| Lists | `NumberStyle` |
| Bookmarks | `BookmarkStart`, `BookmarkEnd` |

### Namespaces

| Namespace | Names |
|---|---|
| `aw.loading` | `LoadOptions`, `MarkdownLoadOptions`, `IResourceLoadingCallback`, `ResourceLoadingAction`, `ResourceLoadingArgs` |
| `aw.saving` | `OoxmlSaveOptions`, `OoxmlCompliance`, `CompressionLevel`, `Zip64Mode`, `MarkdownSaveOptions`, `MarkdownExportAsHtml`, `MarkdownLinkExportMode`, `MarkdownListExportMode`, `MarkdownEmptyParagraphExportMode`, `TableContentAlignment`, `PdfSaveOptions`, `PdfCompliance`, `PdfTextCompression`, `PdfImageCompression`, `PdfPageMode`, `PdfZoomBehavior`, `PdfFontEmbeddingMode`, `OutlineOptions`, `ColorMode` |
| `aw.tables` | `Table`, `Row`, `Cell`, `RowFormat`, `CellFormat`, `CellMerge`, `CellVerticalAlignment`, `PreferredWidth`, `PreferredWidthType` |
| `aw.lists` | `ListFormat`, `ListLevel`, `ListLabel` |
| `aw.fields` | `FieldStart`, `FieldSeparator`, `FieldEnd` |
| `aw.drawing` | `Shape`, `ImageData`, `ImageType` |

Members use the Python naming of Aspose.Words for Python via .NET (`get_text()`, `page_count`,
`first_section`, `paragraph_format`, …), so its
[API reference](https://reference.aspose.com/words/python-net/) describes them too.

</details>

## Documentation & Resources

This library:

- [Example scripts](ApiExamples/)
- [Report a bug or request a feature](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/issues)

Aspose.Words for Python via .NET, the commercial edition with the full feature set:

- [Product page](https://products.aspose.com/words/python-net/)
- [Documentation](https://docs.aspose.com/words/python-net/)
- [API reference of the full product](https://reference.aspose.com/words/python-net/) — this library covers part of it
- [Package on PyPI](https://pypi.org/project/aspose-words/)

## Scope and Limitations

- Save formats: DOCX, DOCM, DOTX, DOTM, the four Flat OPC variants, PDF, Markdown, and plain text.
  Every other `SaveFormat` member (DOC, RTF, HTML, ODT, EPUB, XPS, images, …) exists for API
  compatibility and raises `NotSupportedException`.
- Load formats: DOCX, DOCM, DOTX, DOTM, Flat OPC, DOC, DOT, Markdown, and plain text. HTML, MHTML,
  ODT, EPUB, and PDF input are not supported.
- Text-based RTF is not supported; only `.rtf` files stored in the Word 97-2003 binary format can be
  loaded.
- Some `PdfSaveOptions` settings are accepted for API compatibility but are not yet
  applied during PDF generation: `text_compression`, `page_mode`, `color_mode`,
  `preserve_form_fields`, `embed_full_fonts`, `use_core_fonts`, `font_embedding_mode`,
  `outline_options.expanded_outline_levels` and `outline_options.create_missing_outline_levels`.
  `compliance` sets only the PDF version; PDF/A and PDF/UA conformance is not produced.
- Some `MarkdownSaveOptions` settings are accepted but not yet applied: `export_headers_footers_mode`,
  `force_page_breaks`, `office_math_export_mode`, `image_resolution`, `image_saving_callback` and
  `resource_saving_callback`. `export_as_html` supports `TABLES`; `NON_COMPATIBLE_TABLES` behaves as
  `NONE`. `link_export_mode` applies to links; images are always written inline.
- PDF fonts are not embedded yet. Text is laid out with the fonts installed on the machine, and
  the PDF references the document's fonts by name only, so a PDF viewer shows them with the
  same-named fonts installed on the viewing machine or substitutes similar ones. Font embedding
  is planned.
- On Linux, `libEGL.so.1` and `libGL.so.1` must be installed (see [Installation](#installation)).

For DOC/RTF/HTML writing, the additional load and save formats, and page-layout features beyond
this edition's scope, see
[Aspose.Words for Python via .NET](https://products.aspose.com/words/python-net/), the commercial
edition with the full feature set.

## Development and Testing

Run the examples with [uv](https://docs.astral.sh/uv/) from the repository root; it creates the virtual
environment, installs the package in editable mode and the development dependencies on the first run:

```bash
uv run pytest ApiExamples
```

Run an individual example script directly:

```bash
uv run python ApiExamples/convert_document.py
```

Without uv, install the package in editable mode with the development dependencies and use pytest directly:

```bash
pip install -e ".[dev]"
python -m pytest ApiExamples
```

Example inputs live under `tests/data/input/`; generated output is written to
`ApiExamples/output/` (git-ignored). The library sources are under `src/`.

## License

This project is licensed under the [MIT License](LICENSE). The MIT License permits use, copying,
modification, distribution, sublicensing, and commercial use, provided its copyright and permission
notice are retained. The software is provided without warranty. Third-party components and their
licenses are listed in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).
