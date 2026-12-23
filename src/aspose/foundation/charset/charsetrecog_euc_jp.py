from __future__ import annotations
from aspose.foundation.charset.charsetrecog_euc import CharsetRecog_euc
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
    from aspose.foundation.charset.charsetmultibyterecognizer import CharsetMultiByteRecognizer
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')
    CharsetMultiByteRecognizer = _lazy_import(globals(), 'CharsetMultiByteRecognizer', 'aspose.foundation.charset.charsetmultibyterecognizer', 'CharsetMultiByteRecognizer')


class CharsetRecog_euc_jp(CharsetRecog_euc):
    # TODO:  This set of data comes from the character frequency-
    #        of-occurence analysis tool.  The data needs to be moved
    #        into a resource and loaded from there.
    __common_chars: list[int] = [
    41377, 41378, 41379, 41382, 41404, 41418, 41419, 41430, 41431, 42146, 42148, 42150, 42152,
    42154, 42155, 42156, 42157, 42159, 42161, 42163, 42165, 42167, 42169, 42171, 42173, 42175,
    42176, 42177, 42179, 42180, 42182, 42183, 42184, 42185, 42186, 42187, 42190, 42191, 42192,
    42206, 42207, 42209, 42210, 42212, 42216, 42217, 42218, 42219, 42220, 42223, 42226, 42227,
    42402, 42403, 42404, 42406, 42407, 42410, 42413, 42415, 42416, 42419, 42421, 42423, 42424,
    42425, 42431, 42435, 42438, 42439, 42440, 42441, 42443, 42448, 42453, 42454, 42455, 42462,
    42464, 42465, 42469, 42473, 42474, 42475, 42476, 42477, 42483, 47273, 47572, 47854, 48072,
    48880, 49079, 50410, 50940, 51133, 51896, 51955, 52188, 52689,
]

    def get_language(self) -> str:
        return "ja"

    def get_name(self) -> str:
        return "EUC-JP"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        # The base's Match(det, commonChars) is the two-parameter match_;
        # this class's match_ takes one parameter, so the base is called explicitly.
        confidence = CharsetMultiByteRecognizer.match_(self, det, self.__common_chars)
        return None if confidence == 0 else CharsetMatch(self, confidence)