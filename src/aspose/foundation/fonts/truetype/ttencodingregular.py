from __future__ import annotations
from aspose.foundation.fonts.truetype.ttencoding import TTEncoding
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from dotnet.encoding import Encoding


class TTEncodingRegular(TTEncoding):
    def __init__(self, encoding: Encoding) -> None:
        super().__init__()
        self.__encoding: Encoding = encoding

    def get_string(self, bytes: list[int]) -> str:
        return self.__encoding.get_string(bytes)