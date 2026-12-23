from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation.charset.charsetrecog_8859_5 import CharsetRecog_8859_5
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
    from aspose.foundation.charset.charsetsinglebyterecognizer import CharsetSingleByteRecognizer
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')
    CharsetSingleByteRecognizer = _lazy_import(globals(), 'CharsetSingleByteRecognizer', 'aspose.foundation.charset.charsetsinglebyterecognizer', 'CharsetSingleByteRecognizer')

if TYPE_CHECKING:
    from aspose.foundation.charset.charsetdetector import CharsetDetector


class CharsetRecog_8859_5_ru(CharsetRecog_8859_5):
    __ngrams: list[int] = [
    2150944, 2151134, 2151646, 2152400, 2152480, 2153168, 2153182, 2153936, 2153941, 2154193,
    2154462, 2154464, 2154704, 2154974, 2154978, 2155230, 2156514, 2158050, 13688280, 13689580,
    13884960, 14015468, 14015960, 14016994, 14017056, 14164191, 14210336, 14211104, 14216992,
    14407133, 14407712, 14413021, 14536736, 14538016, 14538965, 14538991, 14540320, 14540498,
    14557394, 14557407, 14557409, 14602784, 14602960, 14603230, 14604576, 14605292, 14605344,
    14606818, 14671579, 14672085, 14672088, 14672094, 14733522, 14734804, 14803664, 14803666,
    14803672, 14806816, 14865883, 14868000, 14868192, 14871584, 15196894, 15459616,
]

    def get_language(self) -> str:
        return "ru"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        confidence = CharsetSingleByteRecognizer.match_(
            det, CharsetRecog_8859_5_ru.__ngrams, CharsetRecog_8859_5._byte_map)
        return None if confidence == 0 else CharsetMatch(self, confidence)