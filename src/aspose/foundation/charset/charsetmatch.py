from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer


class CharsetMatch:
    @overload
    def __init__(self, rec: CharsetRecognizer, conf: int, /) -> None: ...
    @overload
    def __init__(self, conf: int, csName: str, lang: str, /) -> None: ...
    def __init__(self, rec: CharsetRecognizer | int, conf: int | str, lang: str = ..., /) -> None:
        if lang is ...:
            # CharsetMatch(CharsetRecognizer rec, int conf)
            confidence = conf
            charset_name = rec.get_name()
            language = rec.get_language()
        else:
            # CharsetMatch(int conf, string csName, string lang)
            confidence = rec
            charset_name = conf
            language = lang
        self.__confidence: int = confidence
        self.__charset_name: str = charset_name
        self.__language: str = language

    def compare_to(self, other: CharsetMatch) -> int:
        if other is None:
            return 1
        compare_result = 0
        if self.__confidence > other.__confidence:
            compare_result = 1
        elif self.__confidence < other.__confidence:
            compare_result = -1
        return compare_result

    def get_confidence(self) -> int:
        return self.__confidence

    def get_language(self) -> str:
        return self.__language

    def get_name(self) -> str:
        return self.__charset_name