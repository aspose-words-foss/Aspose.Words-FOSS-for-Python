from __future__ import annotations
from aspose.foundation.charset.charsetrecog_8859_7 import CharsetRecog_8859_7
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
    from aspose.foundation.charset.charsetsinglebyterecognizer import CharsetSingleByteRecognizer
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')
    CharsetSingleByteRecognizer = _lazy_import(globals(), 'CharsetSingleByteRecognizer', 'aspose.foundation.charset.charsetsinglebyterecognizer', 'CharsetSingleByteRecognizer')


class CharsetRecog_8859_7_el(CharsetRecog_8859_7):
    __ngrams: list[int] = [
    2154989, 2154992, 2155497, 2155753, 2156016, 2156320, 2157281, 2157797, 2158049, 2158368,
    2158817, 2158831, 2158833, 2159604, 2159605, 2159847, 2159855, 14672160, 14754017, 14754036,
    14805280, 14806304, 14807292, 14807584, 14936545, 15067424, 15069728, 15147252, 15199520,
    15200800, 15278324, 15327520, 15330014, 15331872, 15393257, 15393268, 15525152, 15540449,
    15540453, 15540464, 15589664, 15725088, 15725856, 15790069, 15790575, 15793184, 15868129,
    15868133, 15868138, 15868144, 15868148, 15983904, 15984416, 15987951, 16048416, 16048617,
    16050157, 16050162, 16050666, 16052000, 16052213, 16054765, 16379168, 16706848,
]

    def get_language(self) -> str:
        return "el"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        name = "windows-1253" if det.has_c_1_bytes() else "ISO-8859-7"
        confidence = CharsetSingleByteRecognizer.match_(det, self.__ngrams, CharsetRecog_8859_7._byte_map)
        return None if confidence == 0 else CharsetMatch(confidence, name, "el")