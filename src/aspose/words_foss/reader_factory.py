"""Reader factory and protocol for document format readers.

Provides a common Protocol defining the reader interface and a factory
function that returns the appropriate reader for a given file extension.
"""

from pathlib import Path
from typing import BinaryIO, Protocol, Union, runtime_checkable

from aspose.words_foss import light_document_model as ldm


@runtime_checkable
class DocumentFormatReader(Protocol):
    """Protocol defining the interface all document readers must implement."""

    def load_file(self, filepath: Union[str, Path]) -> None: ...

    def load_stream(self, stream: BinaryIO) -> None: ...

    def load_bytes(self, data: bytes) -> None: ...

    def to_light_document(self) -> ldm.FossDocument: ...


def create_reader(suffix: str) -> DocumentFormatReader:
    """Return the FOSS reader for *suffix* (lowercase extension with dot).

    Only binary DOC remains: it is the DOC gateway's reader. DOCX, Markdown, TXT and RTF are loaded by the
    port's Document (aspose.words_foss.Document); the standalone FOSS readers for them were removed.
    """
    if suffix == ".doc":
        from aspose.words_foss.doc_reader import DocFileReader

        return DocFileReader()
    raise ValueError(
        f"Unsupported format for the standalone FOSS reader: {suffix!r} "
        "(only binary DOC; open other formats with aspose.words_foss.Document)"
    )
