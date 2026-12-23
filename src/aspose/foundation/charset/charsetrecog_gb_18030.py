from __future__ import annotations
from aspose.foundation.charset.charsetmultibyterecognizer import CharsetMultiByteRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')

# CharsetDetector comes later in the dependency order: the annotations name it
# in quotes, and this module does not import it.


class CharsetRecog_gb_18030(CharsetMultiByteRecognizer):
    __common_chars: list[int] = [
    41377, 41378, 41379, 41380, 41392, 41393, 41457, 41459, 41889, 41900, 41914, 45480, 45496,
    45502, 45755, 46025, 46070, 46323, 46525, 46532, 46563, 46767, 46804, 46816, 47010, 47016,
    47037, 47062, 47069, 47284, 47327, 47350, 47531, 47561, 47576, 47610, 47613, 47821, 48039,
    48086, 48097, 48122, 48316, 48347, 48382, 48588, 48845, 48861, 49076, 49094, 49097, 49332,
    49389, 49611, 49883, 50119, 50396, 50410, 50636, 50935, 51192, 51371, 51403, 51413, 51431,
    51663, 51706, 51889, 51893, 51911, 51920, 51926, 51957, 51965, 52460, 52728, 52906, 52932,
    52946, 52965, 53173, 53186, 53206, 53442, 53445, 53456, 53460, 53671, 53930, 53938, 53941,
    53947, 53972, 54211, 54224, 54269, 54466, 54490, 54754, 54992,
]

    def get_language(self) -> str:
        return "zh"

    def get_name(self) -> str:
        return "GB18030"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        # The base's two-argument match_, named on the base: self.match_ would
        # reach this one-argument override.
        confidence = CharsetMultiByteRecognizer.match_(
            self, det, CharsetRecog_gb_18030.__common_chars
        )
        return None if confidence == 0 else CharsetMatch(self, confidence)

    def next_char(self, it: CharsetMultiByteRecognizer.IteratedChar, det: 'CharsetDetector') -> bool:
        it.index = it.nextIndex
        it.error = False

        first_byte = it.charValue = it.next_byte(det)

        if first_byte < 0:
            # Ran off the end of the input data
            it.done = True
            return not it.done

        if first_byte <= 0x80:
            # single byte char
            return not it.done

        second_byte = it.next_byte(det)
        it.charValue = (it.charValue << 8) | second_byte

        if first_byte >= 0x81 and first_byte <= 0xFE:
            # Two byte Char
            if (second_byte >= 0x40 and second_byte <= 0x7E) or (
                second_byte >= 80 and second_byte <= 0xFE
            ):
                return not it.done

            # Four byte char
            if second_byte >= 0x30 and second_byte <= 0x39:
                third_byte = it.next_byte(det)
                if third_byte >= 0x81 and third_byte <= 0xFE:
                    fourth_byte = it.next_byte(det)
                    if fourth_byte >= 0x30 and fourth_byte <= 0x39:
                        value = (it.charValue << 16) | (third_byte << 8) | fourth_byte
                        # C#'s int is 32 bits: from a lead byte of 0x80 up it is negative
                        it.charValue = value - 0x100000000 if value >= 0x80000000 else value
                        return not it.done

            it.error = True
            return not it.done

        return not it.done