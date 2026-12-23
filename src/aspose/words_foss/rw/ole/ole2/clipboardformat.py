from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docbinaryreader
    from aspose.words_foss.model.nrx import docbinarywriter
    from aspose.words_foss.rw.ole import oleutil
    from aspose.foundation.base import stringutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.ole.ole2.standardclipboardformat import StandardClipboardFormat
else:
    docbinaryreader = _lazy_import(globals(), 'docbinaryreader', 'aspose.words_foss.model.nrx', 'docbinaryreader')
    docbinarywriter = _lazy_import(globals(), 'docbinarywriter', 'aspose.words_foss.model.nrx', 'docbinarywriter')
    oleutil = _lazy_import(globals(), 'oleutil', 'aspose.words_foss.rw.ole', 'oleutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StandardClipboardFormat = _lazy_import(globals(), 'StandardClipboardFormat', 'aspose.words_foss.rw.ole.ole2.standardclipboardformat', 'StandardClipboardFormat')


class ClipboardFormat:
    @overload
    def __init__(self, cf: StandardClipboardFormat, /) -> None: ...
    @overload
    def __init__(self, cf: str, /) -> None: ...
    def __init__(self, cf: StandardClipboardFormat | str, /) -> None:
        self.__standard_format = StandardClipboardFormat.None_
        self.__registered_format = None
        if isinstance(cf, StandardClipboardFormat):
            self.__standard_format = cf
        else:
            self.__registered_format = cf

    @staticmethod
    def read(reader: BinaryReader, isUnicode: bool) -> ClipboardFormat:
        # Read clipboard format
        marker_or_length = reader.read_int_32()
        if marker_or_length > 0:
            if isUnicode:
                text = docbinaryreader.read_w_char(reader, marker_or_length)
            else:
                text = oleutil.read_length_prefixed_ansi_string(reader, marker_or_length)
            clipboard_format = ClipboardFormat(text)
        elif marker_or_length < 0:
            clipboard_format = ClipboardFormat(StandardClipboardFormat(reader.read_int_32()))
        else:
            # In case markerOrLength equal 0 there is no data in this structure.
            clipboard_format = ClipboardFormat(StandardClipboardFormat.None_)
        return clipboard_format

    @property
    def registered_format(self) -> str:
        return self.__registered_format

    @property
    def standard_format(self) -> StandardClipboardFormat:
        return self.__standard_format

    def write(self, writer: BinaryWriter, isUnicode: bool) -> None:
        if self.__standard_format != StandardClipboardFormat.None_:
            writer.write_int_32(-1)  # markerOrlength
            writer.write_int_32(int(self.__standard_format))
        elif self.__registered_format is not None and stringutil.has_chars(self.__registered_format):
            if isUnicode:
                docbinarywriter.write_w_char_with_length_chars(self.__registered_format, writer)
            else:
                oleutil.write_length_prefixed_ansi_string(writer, self.__registered_format)
        else:
            writer.write_int_32(0)