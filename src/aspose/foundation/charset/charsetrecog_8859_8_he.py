from __future__ import annotations
from aspose.foundation.charset.charsetrecog_8859_8 import CharsetRecog_8859_8
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetsinglebyterecognizer import CharsetSingleByteRecognizer
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetSingleByteRecognizer = _lazy_import(globals(), 'CharsetSingleByteRecognizer', 'aspose.foundation.charset.charsetsinglebyterecognizer', 'CharsetSingleByteRecognizer')
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetRecog_8859_8_he(CharsetRecog_8859_8):
    __ngrams: list[int] = [
    2154725, 2154732, 2155753, 2155756, 2155758, 2155760, 2157040, 2157810, 2157817, 2158053,
    2158057, 2158565, 2158569, 2160869, 2160873, 2161376, 2161381, 2161385, 14688484, 14688492,
    14688493, 14688506, 14738464, 14738916, 14740512, 14741024, 14754020, 14754029, 14754042,
    14950628, 14950633, 14950636, 14950637, 14950639, 14950648, 14950650, 15002656, 15065120,
    15066144, 15196192, 15327264, 15327520, 15328288, 15474916, 15474925, 15474938, 15528480,
    15530272, 15591913, 15591920, 15591928, 15605988, 15605997, 15606010, 15655200, 15655968,
    15918112, 16326884, 16326893, 16326906, 16376864, 16441376, 16442400, 16442857,
]

    def get_language(self) -> str:
        return "he"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        name = "windows-1255" if det.has_c_1_bytes() else "ISO-8859-8"
        confidence = CharsetSingleByteRecognizer.match_(
            det, CharsetRecog_8859_8_he.__ngrams, CharsetRecog_8859_8._byte_map)
        return None if confidence == 0 else CharsetMatch(confidence, name, "he")