# Aspose.Words FOSS for Python

[![Aspose.Words FOSS for Python](https://products.aspose.org/media/words/python/banner-readme.png)](https://products.aspose.org/words/python/)

Aspose.Words FOSS for Python is a free, open-source, MIT-licensed Python library for working with
Word documents. It loads DOCX, DOC, Markdown and plain-text files into the Aspose.Words document
object model and saves them as DOCX, PDF, Markdown or plain text — all without Microsoft Word or
any COM/Office automation.

The core of the library is a Python port of Aspose.Words FOSS for .NET, so its document model
and API follow the full commercial product,
[Aspose.Words for Python via .NET](https://products.aspose.com/words/python-net/) (`Document`, `SaveFormat`,
`aw.saving.*`, `aw.loading.*`, `NodeType`, …) under the module name `aspose.words_foss`. Only
part of that API is available: see "Supported API" below.

> [!IMPORTANT]
> **Improved DOCX support in this release**
>
> This release significantly improves DOCX support, with more accurate interpretation
> of document structure and formatting, improved layout handling, and higher rendering
> fidelity. The codebase has grown severalfold to support these improvements, and
> some operations may take longer than in previous releases.

## Supported Formats

| Format | Load | Save |
|---|:---:|:---:|
| DOCX, DOCM, DOTX, DOTM | ✓ | ✓ |
| Flat OPC (Word XML package) | ✓ | ✓ |
| DOC, DOT (Word 97-2003) | ✓ | — |
| Markdown | ✓ | ✓ |
| Plain text | ✓ | ✓ |
| PDF | — | ✓ |

## Key Capabilities

- Open any supported input with a single `Document(path_or_stream)` constructor — the format is
  detected from the content.
- Work with the document object model: sections, headers and footers, paragraphs, runs, tables,
  styles, lists, fields, bookmarks, and shapes.
- Export to PDF with a built-in renderer — no external PDF engine. Per-character font fallback,
  bidirectional text and Arabic shaping are supported.
- Export to Markdown: headings, emphasis, lists, tables, links, and images (embedded as base64 or
  written to a folder).
- Load Markdown, including code blocks, embedded base64 images, and hyperlinks that remain
  clickable in DOCX and PDF.
- Save DOCX with control over compliance, compression level, ZIP64 mode, and pretty-printed XML.
- Extract plain text with `Document.get_text()`.

## Installation

```bash
pip install aspose-words-foss
```

Requires Python 3.10 or later; the dependencies are installed automatically.

**Linux:** the `skia-python` dependency needs the system OpenGL loader libraries `libEGL.so.1`
and `libGL.so.1`. Desktop distributions usually have them; minimal and container images (for
example `python:*-slim`) do not:

```bash
sudo apt-get update && sudo apt-get install -y libegl1 libgl1   # Debian / Ubuntu
sudo dnf install -y libglvnd-egl libglvnd-glx                   # Fedora / RHEL
```

In a container that runs as root, omit `sudo`.

No GPU or display is needed — the libraries only have to be loadable. Windows and macOS need
nothing extra.

Verify the install:

```bash
python -c "import aspose.words_foss as aw; aw.Document(); print('aspose.words_foss OK')"
```

## Quick Start

Convert a Word document to PDF and Markdown:

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")  # or .docm, .dotx, .doc, .dot, .md, .txt, Flat OPC .xml
doc.save("report.pdf")
doc.save("report.md")
```

The target format is inferred from the file extension; it can also be stated explicitly:
`doc.save("report.pdf", aw.SaveFormat.PDF)`.

## Examples

### Extract plain text

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")
print(doc.get_text())
```

### Walk the document model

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

### Convert Markdown from memory to DOCX

```python
import io
import aspose.words_foss as aw

markdown = b"# Release Notes\n\nThis build adds **bold** and *italic* support.\n"

doc = aw.Document(io.BytesIO(markdown), aw.loading.MarkdownLoadOptions())
doc.save("notes.docx")
```

### Use save options

```python
import aspose.words_foss as aw

doc = aw.Document("report.docx")

md_opts = aw.saving.MarkdownSaveOptions()
md_opts.export_images_as_base64 = True
doc.save("report.md", md_opts)

docx_opts = aw.saving.OoxmlSaveOptions()
docx_opts.compression_level = aw.saving.CompressionLevel.MAXIMUM
doc.save("report-small.docx", docx_opts)
```

### More examples on GitHub

The scripts use sample files from the repository; clone it to run them.

| Script | What it shows |
|---|---|
| [convert_document.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/convert_document.py) | Every input format to Markdown, PDF and text |
| [convert_to_word_formats.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/convert_to_word_formats.py) | DOC, text and Markdown to DOCX; DOCX to DOCM, DOTX, DOTM and Flat OPC |
| [loading_document.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/loading_document.py) | Opening a document from a path or a stream, with `LoadOptions` |
| [loading_markdown.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/loading_markdown.py) | `MarkdownLoadOptions`, round trips, embedded images, clickable links |
| [working_with_document.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/working_with_document.py) | Document properties, page setup, walking and removing nodes, updating fields |
| [working_with_images.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/working_with_images.py) | Documents with images to every output format |
| [working_with_markdown_save_options.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/working_with_markdown_save_options.py) | Encoding, tables as HTML, list and link modes, images folder or base64 |
| [working_with_ooxml_save_options.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/working_with_ooxml_save_options.py) | Pretty-printed XML, compression, compliance, ZIP64 |
| [working_with_pdf_save_options.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/working_with_pdf_save_options.py) | PDF version, document title, outline levels |
| [working_with_txt_save_options.py](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/ApiExamples/working_with_txt_save_options.py) | Plain text from every input format |

## Supported API

The library covers part of the [API of the full product](https://reference.aspose.com/words/python-net/). These are the public names
it provides:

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

## Limitations

- Fonts are not embedded into the PDF yet. Text is laid out with the fonts installed on the machine
  (extra folders can be added with the `AW_FONTS_FOLDERS` environment variable), and a PDF viewer
  uses fonts of the same name installed on the viewing machine or substitutes similar ones.
- Text-based RTF is not supported; only `.rtf` files stored in the Word 97-2003 binary format can be
  loaded.
- HTML, ODT and EPUB are not supported, and PDF is a save format only. Saving to an unsupported
  format raises `NotSupportedException`.
- PDF/A- and PDF/UA-conformant output is not supported.
- Markdown images are embedded only from relative paths inside the folder of the document (for a
  stream, set `LoadOptions.base_uri`). Images at web addresses are not downloaded by default and
  stay links.

Options that are accepted but not applied yet are listed in the
[full description on GitHub](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python#scope-and-limitations).
For other formats and features, see the commercial
[Aspose.Words for Python via .NET](https://products.aspose.com/words/python-net/), the edition with
the full feature set.

## Links

This library:

- [Source code and examples on GitHub](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python)
- [Report a bug or request a feature](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/issues)

Aspose.Words for Python via .NET, the commercial edition with the full feature set:

- [Product page](https://products.aspose.com/words/python-net/)
- [Documentation](https://docs.aspose.com/words/python-net/)
- [API reference of the full product](https://reference.aspose.com/words/python-net/) — this library covers part of it
- [Package on PyPI](https://pypi.org/project/aspose-words/)

## License

Aspose.Words FOSS for Python (this library) is licensed under the
[MIT License](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/LICENSE).
The commercial Aspose.Words for Python via .NET is a separate product with its own license.

Third-party components and their licenses are listed in
[THIRD-PARTY-NOTICES.md](https://github.com/aspose-words-foss/Aspose.Words-FOSS-for-Python/blob/main/THIRD-PARTY-NOTICES.md).
