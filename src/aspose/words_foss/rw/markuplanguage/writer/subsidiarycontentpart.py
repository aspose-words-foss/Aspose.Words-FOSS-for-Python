from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream


class SubsidiaryContentPart:
    def __init__(self, textEncoding: Encoding, contentType: str, uri: str) -> None:
        self.__text_encoding: Encoding = textEncoding
        self.__content_type: str = contentType
        self.__uri: str = uri

    @property
    def content_type(self) -> str:
        return self.__content_type

    def create_stream(self) -> MemoryStream:
        raise NotImplementedError

    @property
    def is_text(self) -> bool:
        return self.__text_encoding is not None

    @property
    def text_encoding(self) -> Encoding:
        return self.__text_encoding

    @property
    def uri(self) -> str:
        return self.__uri