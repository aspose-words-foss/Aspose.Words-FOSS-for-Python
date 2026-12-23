from __future__ import annotations
from aspose.foundation.charset.charsetiso2022recognizer import CharsetISO2022Recognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetISO_2022RecognizerCN(CharsetISO2022Recognizer):
    def __init__(self) -> None:
        super().__init__()
        self.__escape_sequences: list[list[int]] = [
    [27, 36, 41, 65], [27, 36, 41, 71], [27, 36, 42, 72], [27, 36, 41, 69], [27, 36, 43, 73],
    [27, 36, 43, 74], [27, 36, 43, 75], [27, 36, 43, 76], [27, 36, 43, 77], [27, 78], [27, 79],
]

    def get_name(self) -> str:
        return "x-cp50227"

    def match_(self, det: "CharsetDetector") -> CharsetMatch:
        from aspose.foundation.charset.charsetdetector import CharsetDetector  # late: charsetdetector_mod uses this module
        confidence = CharsetISO2022Recognizer.match_(
            det.get_input_bytes(), det.get_input_len(), self.__escape_sequences)
        return None if confidence == 0 else CharsetMatch(self, confidence)