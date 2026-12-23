from __future__ import annotations
from aspose.foundation.charset.charsetsinglebyterecognizer import CharsetSingleByteRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetRecog_KOI8_R(CharsetSingleByteRecognizer):
    __ngrams: list[int] = [
    2147535, 2148640, 2149313, 2149327, 2150081, 2150085, 2150338, 2150607, 2150610, 2151105,
    2151375, 2151380, 2151631, 2152224, 2152399, 2153153, 2153684, 2154196, 12701385, 12702936,
    12963032, 12963529, 12964820, 12964896, 13094688, 13181136, 13223200, 13224224, 13226272,
    13419982, 13420832, 13424846, 13549856, 13550880, 13552069, 13552081, 13553440, 13553623,
    13574352, 13574355, 13574359, 13617103, 13617696, 13618392, 13618464, 13620180, 13621024,
    13621185, 13684684, 13685445, 13685449, 13685455, 13812183, 13813188, 13881632, 13882561,
    13882569, 13882583, 13944268, 13946656, 13946834, 13948960, 14272544, 14603471,
]
    __byte_map: list[int] = [
    32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32,
    32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 0, 32, 32, 32, 32, 32, 32, 32, 32,
    32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 97, 98, 99, 100, 101, 102,
    103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121,
    122, 32, 32, 32, 32, 32, 32, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
    111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 32, 32, 32, 32, 32, 32, 32, 32, 32,
    32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32,
    32, 32, 32, 32, 32, 32, 32, 163, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32,
    163, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 32, 192, 193, 194, 195, 196, 197, 198, 199,
    200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218,
    219, 220, 221, 222, 223, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205,
    206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222, 223,
]

    def get_language(self) -> str:
        return "ru"

    def get_name(self) -> str:
        return "KOI8-R"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        confidence = CharsetSingleByteRecognizer.match_(
            det, CharsetRecog_KOI8_R.__ngrams, CharsetRecog_KOI8_R.__byte_map)
        return None if confidence == 0 else CharsetMatch(self, confidence)