"""DOCX gateway: load formats the port cannot read (binary DOC/DOT, also when named .rtf) via FOSS readers.

    source --FOSS reader--> LDM --FOSS docx_writer--> DOCX bytes --port DOCX reader--> port Document

v0 goes through a real in-memory ZIP (``io.BytesIO``). MemoryZip (no zip at all) is the next step,
see PLAN.md stage 2.
"""
from __future__ import annotations

import io

import aspose.words_foss as aw  # noqa: E402  (port)
from aspose.words_foss.model.document import fileformatutil  # noqa: E402  (port, not public)
from aspose.words_foss.rw.doc.reader import legacydocumentreader  # noqa: E402  (port, not public)
from aspose.foundation.ss.filesystem import FileSystem  # noqa: E402  (port, not public)


def ldm_to_docx_bytes(ldm_doc) -> bytes:
    from aspose.words_foss.docx_writer.writer import LdmDocxWriter  # FOSS; imported on the first DOC only
    return LdmDocxWriter().write_to_bytes(ldm_doc)


def load_docx_bytes(data: bytes):
    """Load DOCX bytes into a port Document, format given explicitly (no detection)."""
    opts = aw.loading.LoadOptions()
    opts.load_format = aw.LoadFormat.DOCX
    return aw.Document(io.BytesIO(data), opts)


# Formats the port does not read (it raises NotSupportedException("FOSS")) but FOSS does.
# Real (text) RTF is NOT here: the FOSS "RTF reader" only opens .rtf files that are binary DOC inside (OLE2), and the
# port's detector already reports those as Doc. Text RTF ("{\rtf1") is read by neither, so it stays with the port,
# which raises NotSupportedException.
GATEWAY_FORMATS = {aw.LoadFormat.DOC, aw.LoadFormat.DOT, aw.LoadFormat.DOC_PRE_WORD60}


def detected_format(source):
    """LoadFormat detected by the port's own detector (by content, not by extension); stream position is kept."""
    if isinstance(source, str) or hasattr(source, "__fspath__"):
        return aw.LoadFormat(fileformatutil.detect_file_format(str(source)).load_format)
    pos = source.tell()
    try:
        return aw.LoadFormat(fileformatutil.detect_file_format(source).load_format)
    finally:
        source.seek(pos)


# Leading bytes of everything the port's detector reports as Doc / Dot / DocPreWord60 (FileFormatDetector.try_doc,
# the only check that gives these formats): an OLE2 compound file, a Word 2.0 or a Word for Mac 5.0 file.
GATEWAY_PREFIXES = tuple(bytes(p) for p in (FileSystem.structured_storage_signature(),
                                            legacydocumentreader.FilePrefixWord20,
                                            legacydocumentreader.FilePrefixWordForMac50))
_PREFIX_LEN = max(len(p) for p in GATEWAY_PREFIXES)


def may_need_gateway(source) -> bool:
    """False when the first bytes of `source` (from its current position, as the detector reads them) carry none of
    the GATEWAY_PREFIXES: then the full format detection is not needed. Stream position is kept; an unreadable
    source answers True, so the detection reports the error as before."""
    try:
        if isinstance(source, str) or hasattr(source, "__fspath__"):
            with open(str(source), "rb") as f:
                head = f.read(_PREFIX_LEN)
        else:
            pos = source.tell()
            try:
                head = b""
                while len(head) < _PREFIX_LEN:
                    chunk = source.read(_PREFIX_LEN - len(head))
                    if not chunk:
                        break
                    head += bytes(chunk)
            finally:
                source.seek(pos)
    except Exception:  # noqa: BLE001 - leave the verdict (and the error) to the port's detector
        return True
    return head.startswith(GATEWAY_PREFIXES)


def needs_gateway(source, load_options=None) -> bool:
    """True if `source` must enter the port through the DOCX gateway.

    An explicit LoadOptions.load_format decides; otherwise the content is detected (a .rtf that is really a binary
    DOC, a DOC renamed to .docx, ... go the right way) - only when its first bytes can be one of the GATEWAY_FORMATS.
    """
    explicit = getattr(load_options, "load_format", aw.LoadFormat.AUTO)
    if explicit != aw.LoadFormat.AUTO:
        return explicit in GATEWAY_FORMATS
    return may_need_gateway(source) and detected_format(source) in GATEWAY_FORMATS


def docx_bytes_via_foss(source, load_format=None) -> bytes:
    """FOSS reader -> LDM -> FOSS docx_writer: DOCX bytes for a binary DOC/DOT source (path or stream)."""
    from aspose.words_foss.document import FossDocument, FossLoadFormat, FossLoadOptions  # FOSS; first DOC only
    fmt = load_format if load_format not in (None, aw.LoadFormat.AUTO) else detected_format(source)
    options = FossLoadOptions()
    # FOSS picks its reader by file extension unless told the format: the detected one is passed on.
    options.load_format = FossLoadFormat.DOC if fmt in GATEWAY_FORMATS else FossLoadFormat.AUTO
    if not isinstance(source, str) and not hasattr(source, "__fspath__"):
        source.seek(0)
    else:
        source = str(source)
    return ldm_to_docx_bytes(FossDocument(source, options).light_document_model)


def load_via_foss(source, load_format=None):
    """Load a binary DOC/DOT source (path or stream) into a port Document through the gateway."""
    return load_docx_bytes(docx_bytes_via_foss(source, load_format))
