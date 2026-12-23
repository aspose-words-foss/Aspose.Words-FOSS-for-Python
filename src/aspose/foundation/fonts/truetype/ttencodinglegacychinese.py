from __future__ import annotations
from aspose.foundation.fonts.truetype.ttencoding import TTEncoding
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class TTEncodingLegacyChinese(TTEncoding):
    def __init__(self, encoding: Encoding) -> None:
        super().__init__()
        self.__encoding: Encoding = encoding

    @staticmethod
    def check_extra_bytes(bytes: list[int]) -> bool:
        if len(bytes) % 2 == 1:
            return False
        for i in range(len(bytes)):
            if i % 2 == 0 and bytes[i] != 0:
                return False
        return True

    def get_string(self, bytes: list[int]) -> str:
        # Generally PRC encoding seems to be handled well by system GB2312 encoding.
        # But in case of WORDSNET-20026 there are additional zero byte for each encoded byte for some reason.
        actual_bytes = bytes
        if TTEncodingLegacyChinese.check_extra_bytes(bytes):
            actual_bytes = TTEncodingLegacyChinese.remove_extra_bytes(bytes)

        # fix Java problem with empty string
        text = self.__encoding.get_string(actual_bytes)
        if len(text) == 0:
            return Encoding.get_encoding("gb2312").get_string(actual_bytes)
        return text

    @staticmethod
    def remove_extra_bytes(bytes: list[int]) -> list[int]:
        result = [0] * (len(bytes) // 2)
        for i in range(len(result)):
            result[i] = bytes[i * 2 + 1]
        return result