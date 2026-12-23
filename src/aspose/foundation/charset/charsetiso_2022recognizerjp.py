from __future__ import annotations
from aspose.foundation.charset.charsetiso2022recognizer import CharsetISO2022Recognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetISO_2022RecognizerJP(CharsetISO2022Recognizer):
    def __init__(self) -> None:
        super().__init__()
        self.__escape_sequences: list[list[int]] = [
    [27, 36, 40, 67], [27, 36, 40, 68], [27, 36, 64], [27, 36, 65], [27, 36, 66], [27, 38, 64],
    [27, 40, 66], [27, 40, 72], [27, 40, 73], [27, 40, 74], [27, 46, 65], [27, 46, 70],
]

    def get_name(self) -> str:
        return "ISO-2022-JP"

    def match_(self, det: "CharsetDetector") -> CharsetMatch:
        confidence = CharsetISO2022Recognizer.match_(
            det.get_input_bytes(), det.get_input_len(), self.__escape_sequences
        )
        return None if confidence == 0 else CharsetMatch(self, confidence)