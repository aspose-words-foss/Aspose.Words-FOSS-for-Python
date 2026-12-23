from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.markuplanguage.writer.subsidiarycontentpart import SubsidiaryContentPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class BinaryContentPart(SubsidiaryContentPart):
    @overload
    def __init__(self, contentType: str, uri: str, data: list[int], /) -> None: ...
    @overload
    def __init__(self, contentType: str, uri: str, stream: MemoryStream, /) -> None: ...
    @overload
    def __init__(self, contentType: str, uri: str, data: list[int], offset: int, length: int, /) -> None: ...
    @overload
    def __init__(self, textEncoding: Encoding, contentType: str, uri: str, stream: MemoryStream, /) -> None: ...
    @overload
    def __init__(self, textEncoding: Encoding, contentType: str, uri: str, data: list[int], offset: int, length: int, /) -> None: ...
    def __init__(self, contentType: str | Encoding, uri: str, data: list[int] | MemoryStream | str, offset: int | MemoryStream | list[int] = ..., length: int = ..., length_6: int = ..., /) -> None:
        # Arguments the caller left out arrive as ...; the longest form present decides the overload.
        if length_6 is not ...:
            # (textEncoding, contentType, uri, data, offset, length)
            text_encoding, content_type, uri_, bytes_, start, count = contentType, uri, data, offset, length, length_6
        elif length is not ...:
            # (contentType, uri, data, offset, length)
            text_encoding, content_type, uri_, bytes_, start, count = None, contentType, uri, data, offset, length
        elif offset is not ...:
            # (textEncoding, contentType, uri, stream)
            text_encoding, content_type, uri_ = contentType, uri, data
            bytes_, start, count = offset.get_buffer(), 0, offset.length
        else:
            # (contentType, uri, data) or (contentType, uri, stream)
            text_encoding, content_type, uri_ = None, contentType, uri
            if isinstance(data, MemoryStream):
                bytes_, start, count = data.get_buffer(), 0, data.length
            else:
                bytes_, start, count = data, 0, len(data)
        super().__init__(text_encoding, content_type, uri_)
        self.__data: list[int] = bytes_
        self.__offset: int = start
        self.__length: int = ((count + 2147483648) & 4294967295) - 2147483648

    def create_stream(self) -> MemoryStream:
        # Return a read-only stream. However, we keep the base array publicly visible, because it was publicly visible
        # when this class was created.
        return MemoryStream(self.__data, self.__offset, self.__length, False, True)