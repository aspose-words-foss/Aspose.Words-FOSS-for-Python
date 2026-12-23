from __future__ import annotations
from aspose.foundation.charset.charsetunicoderecognizer import CharsetUnicodeRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class Charset_UTF_32Recognizer(CharsetUnicodeRecognizer):
    def get_char(self, input: list[int], index: int) -> int:
        raise NotImplementedError

    def match_(self, det: "CharsetDetector") -> CharsetMatch:
        # CharsetDetector is written after this group, so it is imported here, not at the top
        from aspose.foundation.charset.charsetdetector import CharsetDetector

        input = det.get_raw_input()
        # a length is never negative, so // is C#'s truncating division here
        limit = (det.get_raw_length() // 4) * 4
        num_valid = 0
        num_invalid = 0
        has_bom = False
        confidence = 0

        if limit == 0:
            return None

        if self.get_char(input, 0) == 0x0000FEFF:
            has_bom = True

        for i in range(0, limit, 4):
            ch = self.get_char(input, i)

            if ch < 0 or ch >= 0x10FFFF or (0xD800 <= ch <= 0xDFFF):
                num_invalid += 1
            else:
                num_valid += 1

        # Cook up some sort of confidence score, based on presence of a BOM and the existence of valid and/or invalid multi-byte sequences.
        if has_bom and num_invalid == 0:
            confidence = 100
        elif has_bom and num_valid > num_invalid * 10:
            confidence = 80
        elif num_valid > 3 and num_invalid == 0:
            confidence = 100
        elif num_valid > 0 and num_invalid == 0:
            confidence = 80
        elif num_valid > num_invalid * 10:
            # Probably corrupt UTF-32BE data.  Valid sequences aren't likely by chance.
            confidence = 25

        return None if confidence == 0 else CharsetMatch(self, confidence)