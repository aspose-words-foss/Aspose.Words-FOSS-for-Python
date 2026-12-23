from __future__ import annotations
from aspose.foundation.charset.charsetiso2022recognizer import CharsetISO2022Recognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetISO_2022RecognizerKR(CharsetISO2022Recognizer):
    def __init__(self) -> None:
        super().__init__()
        self.__escape_sequences = [[0x1B, 0x24, 0x29, 0x43]]

    def get_name(self) -> str:
        return "ISO-2022-KR"

    def match_(self, det: "CharsetDetector") -> CharsetMatch:
        confidence = CharsetISO2022Recognizer.match_(
            det.get_input_bytes(), det.get_input_len(), self.__escape_sequences)
        return None if confidence == 0 else CharsetMatch(self, confidence)