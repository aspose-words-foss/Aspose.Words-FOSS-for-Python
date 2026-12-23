from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.ole.moniker.monikerbase import MonikerBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docbinaryreader
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.exceptions import NotImplementedException
else:
    docbinaryreader = _lazy_import(globals(), 'docbinaryreader', 'aspose.words_foss.model.nrx', 'docbinaryreader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class ItemMoniker(MonikerBase):
    __delimeter: str
    __item: str

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, delimeter: str, item: str, /) -> None: ...
    def __init__(self, delimeter: str = ..., item: str = ..., /) -> None:
        if delimeter is ...:
            self.__delimeter = None
            self.__item = None
        else:
            self.__delimeter = delimeter
            self.__item = item

    @property
    def cls_id(self) -> str:
        return MonikerBase._item_moniker_cls_id

    @property
    def delimeter(self) -> str:
        return self.__delimeter

    @property
    def item(self) -> str:
        return self.__item

    def read(self, reader: BinaryReader) -> None:
        delimeter_length = reader.read_int_32()
        self.__delimeter = ItemMoniker.read_ansi_null_terminated(reader)
        # C# Length counts UTF-16 code units.
        delimeter_units = len(self.__delimeter.encode("utf-16-le", "surrogatepass")) // 2
        # include terminator
        delimeter_unicode_size = delimeter_length - (delimeter_units + 1)
        if delimeter_unicode_size > 0:
            # There is delimeterUnicode field.
            self.__delimeter = docbinaryreader.read_w_char(
                reader, delimeter_unicode_size // 2
            )

        item_length = reader.read_int_32()
        self.__item = ItemMoniker.read_ansi_null_terminated(reader)
        item_units = len(self.__item.encode("utf-16-le", "surrogatepass")) // 2
        # include terminator
        item_unicode_size = item_length - (item_units + 1)
        if item_unicode_size > 0:
            # There is itemUnicode field.
            self.__item = docbinaryreader.read_w_char(
                reader, item_unicode_size // 2
            )

    @staticmethod
    def read_ansi_null_terminated(reader: BinaryReader) -> str:
        start_pos = int(reader.base_stream.tell())

        while reader.read_byte() != 0:
            # Do nothing, just read the bytes.
            pass

        end_pos = int(reader.base_stream.tell())

        reader.base_stream.seek(start_pos)
        data = reader.read_bytes(end_pos - start_pos)

        return Encoding.default.get_string(data, 0, len(data) - 1)

    def write(self, writer: BinaryWriter) -> None:
        # AM. We never write this moniker so implementaion is postponed.
        raise NotImplementedException()