from __future__ import annotations
from aspose.foundation.charset.charsetmultibyterecognizer import CharsetMultiByteRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetRecog_sjis(CharsetMultiByteRecognizer):
    # Character frequency data for Shift_JIS.
    __common_chars: list[int] = [
    33088, 33089, 33090, 33093, 33115, 33129, 33130, 33141, 33142, 33440, 33442, 33444, 33449,
    33450, 33451, 33453, 33455, 33457, 33459, 33461, 33463, 33469, 33470, 33473, 33476, 33477,
    33478, 33480, 33481, 33484, 33485, 33500, 33504, 33511, 33512, 33513, 33514, 33520, 33521,
    33601, 33603, 33614, 33615, 33624, 33630, 33634, 33639, 33653, 33654, 33673, 33674, 33675,
    33677, 33683, 36502, 37882, 38314,
]

    def get_language(self) -> str:
        return "ja"

    def get_name(self) -> str:
        return "Shift_JIS"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        # This override shadows the base class's two-argument match_,
        # so that method is called through its class.
        confidence = CharsetMultiByteRecognizer.match_(self, det, self.__common_chars)
        return None if confidence == 0 else CharsetMatch(self, confidence)

    def next_char(self, it: CharsetMultiByteRecognizer.IteratedChar, det: 'CharsetDetector') -> bool:
        it.index = it.nextIndex
        it.error = False
        it.charValue = it.next_byte(det)

        first_byte = it.charValue
        if first_byte < 0:
            return False

        # WORDSNET-23607 Check allowed characters in accordance with
        # https://en.wikipedia.org/wiki/Shift_JIS#With_vendor_or_JIS_X_0213_extensions
        # ASCII
        if first_byte <= 0x80:
            return True

        # Katakana
        if first_byte >= 0xA0 and first_byte <= 0xDF:
            return True

        # Not used as first byte, used by some single byte extensions.
        if first_byte >= 0xFD and first_byte <= 0xFF:
            return True

        # Double-byte
        if (first_byte >= 0x81 and first_byte <= 0x9F) or (first_byte >= 0xE0 and first_byte <= 0xFC):
            second_byte = it.next_byte(det)
            if second_byte < 0:
                return False

            it.charValue = (first_byte << 8) | second_byte

            # Check either second byte is correct.
            if (second_byte >= 0x40 and second_byte <= 0x7E) or (second_byte >= 0x80 and second_byte <= 0xFC):
                return True

        it.error = True
        return True