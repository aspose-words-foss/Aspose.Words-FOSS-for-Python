from __future__ import annotations
from aspose.foundation.charset.charsetrecog_euc import CharsetRecog_euc
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmultibyterecognizer import CharsetMultiByteRecognizer
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMultiByteRecognizer = _lazy_import(globals(), 'CharsetMultiByteRecognizer', 'aspose.foundation.charset.charsetmultibyterecognizer', 'CharsetMultiByteRecognizer')
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


class CharsetRecog_euc_kr(CharsetRecog_euc):
    # Character frequency-of-occurrence data used to score EUC-KR text.
    __common_chars: list[int] = [
    45217, 45235, 45253, 45261, 45268, 45286, 45293, 45304, 45306, 45308, 45496, 45497, 45511,
    45527, 45538, 45994, 46011, 46274, 46287, 46297, 46315, 46501, 46517, 46527, 46535, 46569,
    46835, 47023, 47042, 47054, 47270, 47278, 47286, 47288, 47291, 47337, 47531, 47534, 47564,
    47566, 47613, 47800, 47822, 47824, 47857, 48103, 48115, 48125, 48301, 48314, 48338, 48374,
    48570, 48576, 48579, 48581, 48838, 48840, 48863, 48878, 48888, 48890, 49057, 49065, 49088,
    49124, 49131, 49132, 49144, 49319, 49327, 49336, 49338, 49339, 49341, 49351, 49356, 49358,
    49359, 49366, 49370, 49381, 49403, 49404, 49572, 49574, 49590, 49622, 49631, 49654, 49656,
    50337, 50637, 50862, 51151, 51153, 51154, 51160, 51173, 51373,
]

    def get_language(self) -> str:
        return "ko"

    def get_name(self) -> str:
        return "EUC-KR"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        confidence = CharsetMultiByteRecognizer.match_(self, det, CharsetRecog_euc_kr.__common_chars)
        return None if confidence == 0 else CharsetMatch(self, confidence)