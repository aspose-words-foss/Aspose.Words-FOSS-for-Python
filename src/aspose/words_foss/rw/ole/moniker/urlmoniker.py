from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.ole.moniker.monikerbase import MonikerBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.moniker import monikerbase
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import StringBuilder
else:
    monikerbase = _lazy_import(globals(), 'monikerbase', 'aspose.words_foss.rw.ole.moniker', 'monikerbase')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class UrlMoniker(MonikerBase):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, url: str, /) -> None: ...
    def __init__(self, url: str = ..., /) -> None:
        super().__init__()
        self.__url = None if url is ... else url

    @property
    def cls_id(self) -> str:
        return monikerbase.MonikerBase._url_moniker_cls_id

    def read(self, reader: BinaryReader) -> None:
        length = reader.read_int_32()

        start_pos = ((reader.base_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31

        sb = StringBuilder()
        while (reader.base_stream.tell() - start_pos) < length:
            ch = reader.read_u_int_16()
            if ch == 0x00:
                break
            sb.append(chr(ch))
        self.__url = sb.to_string()

        if (reader.base_stream.tell() - start_pos) < length:
            # This field MUST equal {0xF4815879, 0x1D3B, 0x487F, 0xAF, 0x2C, 0x82, 0x5D, 0xC4, 0x85, 0x27, 0x63} if present.
            reader.read_bytes(16)  # Guid serialGuid

            serial_version = reader.read_int_32()

            reader.read_int_32()  # int uriFlags

    @property
    def url(self) -> str:
        return self.__url

    def write(self, writer: BinaryWriter) -> None:
        unicode_bytes = Encoding.unicode.get_bytes(self.__url if self.__url is not None else "")

        writer.write_int_32(len(unicode_bytes) + 2)  # zero terminator
        writer.write_bytes(unicode_bytes)
        writer.write_byte(0x00)
        writer.write_byte(0x00)

        # Do not write other data.