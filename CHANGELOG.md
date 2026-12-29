# Changelog

## 26.12.0

Aspose.Words FOSS for Python reads and writes Word documents without Microsoft Word. Its core is a Python port of
Aspose.Words FOSS for .NET; the API follows Aspose.Words for Python via .NET under the name `aspose.words_foss`.

- **Load** DOCX, DOCM, DOTX, DOTM, Flat OPC, DOC, DOT (Word 97-2003), Markdown and plain text, from a file or a
  stream; the format is detected from the content.
- **Save** as DOCX, DOCM, DOTX, DOTM, Flat OPC, PDF, Markdown or plain text.
- **Document model**: sections, headers and footers, paragraphs, runs, tables, styles, lists, fields, bookmarks and
  shapes.
- **DOCX**: more accurate interpretation of structure and formatting; compliance, compression level, ZIP64 mode and
  pretty-printed XML are set with `OoxmlSaveOptions`.
- **PDF**: a built-in renderer with per-character font fallback, bidirectional text and Arabic shaping; extra font
  folders are set with the `AW_FONTS_FOLDERS` environment variable.
- **Markdown export**: headings, emphasis, lists, tables (optionally as HTML), links, and images (as base64 or in a
  folder).
- **Markdown import**: also inline and fenced code. Images are embedded when they are local files next to the
  document; images at web addresses are not downloaded by default.

Known limits: fonts are not embedded into PDF yet, text-based RTF is not supported, and some operations may take
longer than in previous releases. See "Scope and Limitations" in the README.

Requires Python 3.10 or later.
