from __future__ import annotations
from aspose.foundation.charset.charsetunicoderecognizer import CharsetUnicodeRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class Charset_UTF_16_BERecognizer(CharsetUnicodeRecognizer):
    def get_name(self) -> str:
        return "UTF-16BE"

    # CharsetDetector is written after this group, so it is named in quotes and
    # not imported here: this method only calls get_raw_input on it.
    def match_(self, det: "CharsetDetector") -> CharsetMatch:
        input_bytes = det.get_raw_input()
        confidence = 10

        bytes_to_check = min(len(input_bytes), 30)
        for char_index in range(0, bytes_to_check - 1, 2):
            code_unit = CharsetUnicodeRecognizer.code_unit_16_from_bytes(
                input_bytes[char_index], input_bytes[char_index + 1]
            )
            if char_index == 0 and code_unit == 0xFEFF:
                confidence = 100
                break
            confidence = CharsetUnicodeRecognizer.adjust_confidence(code_unit, confidence)
            if confidence == 0 or confidence == 100:
                break

        if bytes_to_check < 4 and confidence < 100:
            confidence = 0

        if confidence > 0:
            return CharsetMatch(self, confidence)

        return None