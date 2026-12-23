from __future__ import annotations
import typing
from typing import overload

from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StreamReader
    from aspose.words_foss.rw.odt.reader.odtpartreader import OdtPartReader
    from aspose.words_foss.rw.odt import odtcontenttypes
else:
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    OdtPartReader = _lazy_import(globals(), 'OdtPartReader', 'aspose.words_foss.rw.odt.reader.odtpartreader', 'OdtPartReader')
    odtcontenttypes = _lazy_import(globals(), 'odtcontenttypes', 'aspose.words_foss.rw.odt', 'odtcontenttypes')


@overload
def detect_load_format(mimeTypeStream: typing.IO[bytes], /) -> LoadFormat: ...
@overload
def detect_load_format(mimeType: str, /) -> LoadFormat: ...
def detect_load_format(mimeTypeStream: typing.IO[bytes] | str, /) -> LoadFormat:
    if isinstance(mimeTypeStream, str):
        mime_type = mimeTypeStream
    else:
        reader = StreamReader(mimeTypeStream)
        mime_type = reader.read_line()

    # WORDSNET-23560 Added 'OpenDocument Master Document' mime type.
    if mime_type == odtcontenttypes.OpenDocumentText or mime_type == odtcontenttypes.OpenDocumentMasterDocument:
        return LoadFormat.Odt
    if mime_type == odtcontenttypes.OpenDocumentTextTemplate:
        return LoadFormat.Ott
    return LoadFormat.Unknown


def detect_load_format_by_manifest(manifestStream: typing.IO[bytes]) -> LoadFormat:
    part_reader = OdtPartReader(manifestStream)

    while part_reader.read_child("manifest"):
        if part_reader.local_name == "file-entry":
            media_type = ""
            full_path = ""

            while part_reader.move_to_next_attribute():
                if part_reader.local_name == "full-path":
                    full_path = part_reader.value
                if part_reader.local_name == "media-type":
                    media_type = part_reader.value

            if full_path == "/":
                return detect_load_format(media_type)
        else:
            part_reader.ignore_element()

    return LoadFormat.Unknown


def is_digital_signature_present(documentSignaturesStream: typing.IO[bytes]) -> bool:
    part_reader = OdtPartReader(documentSignaturesStream)

    while part_reader.read_child("document-signatures"):
        if part_reader.local_name == "Signature":
            return True

        part_reader.ignore_element()

    return False


def is_encrypted(manifestStream: typing.IO[bytes]) -> bool:
    part_reader = OdtPartReader(manifestStream)

    while part_reader.read_child("manifest"):
        if part_reader.local_name == "file-entry":
            while part_reader.read_child("file-entry"):
                if part_reader.local_name == "encryption-data":
                    return True

                part_reader.ignore_element()
        else:
            part_reader.ignore_element()

    return False