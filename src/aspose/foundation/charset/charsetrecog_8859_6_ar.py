from __future__ import annotations
from aspose.foundation.charset.charsetrecog_8859_6 import CharsetRecog_8859_6
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
    from aspose.foundation.charset.charsetsinglebyterecognizer import CharsetSingleByteRecognizer
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')
    CharsetSingleByteRecognizer = _lazy_import(globals(), 'CharsetSingleByteRecognizer', 'aspose.foundation.charset.charsetsinglebyterecognizer', 'CharsetSingleByteRecognizer')


class CharsetRecog_8859_6_ar(CharsetRecog_8859_6):
    def __init__(self) -> None:
        super().__init__()
        self.__ngrams: list[int] = [
    2148324, 2148326, 2148551, 2152932, 2154986, 2155748, 2156006, 2156743, 13050055, 13091104,
    13093408, 13095200, 13100064, 13100227, 13100231, 13100232, 13100234, 13100236, 13100237,
    13100239, 13100243, 13100249, 13100258, 13100261, 13100264, 13100266, 13100320, 13100576,
    13100746, 13115591, 13181127, 13181153, 13181156, 13181157, 13181160, 13246663, 13574343,
    13617440, 13705415, 13748512, 13836487, 14229703, 14279913, 14805536, 14950599, 14993696,
    15001888, 15002144, 15016135, 15058720, 15059232, 15066656, 15081671, 15147207, 15189792,
    15255524, 15263264, 15278279, 15343815, 15343845, 15343848, 15386912, 15388960, 15394336,
]

    def get_language(self) -> str:
        return "ar"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        confidence = CharsetSingleByteRecognizer.match_(det, self.__ngrams, self._byte_map)
        return None if confidence == 0 else CharsetMatch(self, confidence)