from __future__ import annotations
from aspose.foundation.charset.charsetunicoderecognizer import CharsetUnicodeRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class Charset_UTF_16_LERecognizer(CharsetUnicodeRecognizer):
    def get_name(self) -> str:
        return "UTF-16LE"

    def match_(self, det: "CharsetDetector") -> CharsetMatch:
        from aspose.foundation.charset.charsetdetector import CharsetDetector

        input_ = det.get_raw_input()
        confidence = 10

        bytes_to_check = min(len(input_), 30)
        for char_index in range(0, bytes_to_check - 1, 2):
            code_unit = CharsetUnicodeRecognizer.code_unit_16_from_bytes(
                input_[char_index + 1], input_[char_index])
            if char_index == 0 and code_unit == 0xFEFF:
                confidence = 100
                break

            confidence = CharsetUnicodeRecognizer.adjust_confidence(
                code_unit, confidence)
            if confidence == 0 or confidence == 100:
                break

        if bytes_to_check < 4 and confidence < 100:
            confidence = 0

        if confidence > 0:
            return CharsetMatch(self, confidence)

        return None