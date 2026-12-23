from __future__ import annotations
from aspose.foundation.charset.charsetmultibyterecognizer import CharsetMultiByteRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetRecog_big5(CharsetMultiByteRecognizer):
    # TODO: This set of data comes from the character frequency-of-occurence
    #       analysis tool. The data needs to be moved into a resource and
    #       loaded from there.
    __common_chars: list[int] = [
    41280, 41281, 41282, 41283, 41287, 41289, 41333, 41334, 42048, 42054, 42055, 42056, 42065,
    42068, 42071, 42084, 42090, 42092, 42103, 42147, 42148, 42151, 42177, 42190, 42193, 42207,
    42216, 42237, 42304, 42312, 42328, 42345, 42445, 42471, 42583, 42593, 42594, 42600, 42608,
    42664, 42675, 42681, 42707, 42715, 42726, 42738, 42816, 42833, 42841, 42970, 43171, 43173,
    43181, 43217, 43219, 43236, 43260, 43456, 43474, 43507, 43627, 43706, 43710, 43724, 43772,
    44103, 44111, 44208, 44242, 44377, 44745, 45024, 45290, 45423, 45747, 45764, 45935, 46156,
    46158, 46412, 46501, 46525, 46544, 46552, 46705, 47085, 47207, 47428, 47832, 47940, 48033,
    48593, 49860, 50105, 50240, 50271,
]

    def get_language(self) -> str:
        return "zh"

    def get_name(self) -> str:
        return "Big5"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        confidence = CharsetMultiByteRecognizer.match_(self, det, CharsetRecog_big5.__common_chars)
        return None if confidence == 0 else CharsetMatch(self, confidence)

    def next_char(self, it: 'CharsetMultiByteRecognizer.IteratedChar', det: 'CharsetDetector') -> bool:
        it.index = it.nextIndex
        it.error = False
        first_byte = it.charValue = it.next_byte(det)
        if first_byte < 0:
            return False

        if first_byte <= 0x7F or first_byte == 0xFF:
            # single byte character.
            return True

        second_byte = it.next_byte(det)
        if second_byte < 0:
            return False

        it.charValue = (it.charValue << 8) | second_byte

        if second_byte < 0x40 or second_byte == 0x7F or second_byte == 0xFF:
            it.error = True

        return True