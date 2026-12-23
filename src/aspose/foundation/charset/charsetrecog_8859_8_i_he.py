from __future__ import annotations
from aspose.foundation.charset.charsetrecog_8859_8 import CharsetRecog_8859_8
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
    from aspose.foundation.charset.charsetsinglebyterecognizer import CharsetSingleByteRecognizer
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')
    CharsetSingleByteRecognizer = _lazy_import(globals(), 'CharsetSingleByteRecognizer', 'aspose.foundation.charset.charsetsinglebyterecognizer', 'CharsetSingleByteRecognizer')


class CharsetRecog_8859_8_I_he(CharsetRecog_8859_8):
    __ngrams: list[int] = [
    2154725, 2154727, 2154729, 2154746, 2154985, 2154990, 2155744, 2155749, 2155753, 2155758,
    2155762, 2155769, 2155770, 2157792, 2157796, 2158304, 2159340, 2161132, 14744096, 14950624,
    14950625, 14950628, 14950636, 14950638, 14950649, 15001056, 15065120, 15068448, 15068960,
    15071264, 15071776, 15278308, 15328288, 15328762, 15329773, 15330592, 15331104, 15333408,
    15333920, 15474912, 15474916, 15523872, 15524896, 15540448, 15540449, 15540452, 15540460,
    15540462, 15540473, 15655968, 15671524, 15787040, 15788320, 15788525, 15920160, 16261348,
    16312813, 16378912, 16392416, 16392417, 16392420, 16392428, 16392430, 16392441,
]

    def get_language(self) -> str:
        return "he"

    def get_name(self) -> str:
        return "ISO-8859-8-I"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        name = "windows-1255" if det.has_c_1_bytes() else "ISO-8859-8-I"
        confidence = CharsetSingleByteRecognizer.match_(det, self.__ngrams, CharsetRecog_8859_8._byte_map)
        return None if confidence == 0 else CharsetMatch(confidence, name, "he")