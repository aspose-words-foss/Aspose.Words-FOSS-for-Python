from __future__ import annotations
import math
import struct

from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')


def _to_int32(value: float) -> int:
    # (int) of a double: truncates toward zero and saturates; NaN gives 0.
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _single(value: int) -> float:
    # (float) of an int: rounds to single precision as C# does.
    return struct.unpack("f", struct.pack("f", value))[0]


class CharsetMultiByteRecognizer(CharsetRecognizer):
    __bad_chars_threshold: float = 0.03

    class IteratedChar:
        def __init__(self) -> None:
            self.charValue: int = 0  # 1-4 bytes from the raw input data
            self.index: int = 0
            self.nextIndex: int = 0
            self.error: bool = False
            self.done: bool = False

        def next_byte(self, det: 'CharsetDetector') -> int:
            if self.nextIndex >= det.get_raw_length():
                self.done = True
                return -1
            byte_value = det.get_raw_input()[self.nextIndex] & 0x00FF
            self.nextIndex += 1
            return byte_value

        def reset(self) -> None:
            self.charValue = 0
            self.index = -1
            self.nextIndex = 0
            self.error = False
            self.done = False

    def next_char(self, it: 'CharsetMultiByteRecognizer.IteratedChar', det: 'CharsetDetector') -> bool:
        raise NotImplementedError

    def match_(self, det: 'CharsetDetector', commonChars: list[int]) -> int:
        single_byte_char_count = 0  # TODO Do we really need this?
        double_byte_char_count = 0
        common_char_count = 0
        bad_char_count = 0
        total_char_count = 0
        confidence = 0

        it = CharsetMultiByteRecognizer.IteratedChar()
        it.reset()
        while self.next_char(it, det):
            total_char_count += 1
            if it.error:
                bad_char_count += 1
            else:
                cv = it.charValue & 0xFFFFFFFF
                if cv <= 0xFF:
                    single_byte_char_count += 1
                else:
                    double_byte_char_count += 1
                    # NOTE: This assumes that there are no 4-byte common chars.
                    if commonChars is not None:
                        # (int)cv: keeps the low 32 bits as a signed int.
                        int_cv = ((cv + 0x80000000) & 0xFFFFFFFF) - 0x80000000
                        if arrayutil.binary_search(commonChars, 0, len(commonChars), int_cv) >= 0:
                            common_char_count += 1

        if double_byte_char_count <= 10 and bad_char_count == 0:
            # Not many multi-byte chars.
            if double_byte_char_count == 0 and total_char_count < 10:
                # No multi-byte sequences and few non-ASCII bytes: no confidence.
                confidence = 0
            else:
                # ASCII or ISO file: not our encoding, but not incompatible with it.
                # WORDSNET-16775 Give commonCharCount a chance on short strings.
                confidence = 10 + common_char_count
            return confidence

        # No match if there are too many characters that don't fit the encoding scheme.
        if bad_char_count / total_char_count > self.__bad_chars_threshold:
            confidence = 0
            return confidence

        if commonChars is None:
            # No statistics on frequently occurring characters: assess confidence
            # on having a reasonable number of multi-byte characters.
            confidence = 30 + double_byte_char_count - 20 * bad_char_count
            if confidence > 100:
                confidence = 100
        else:
            # Frequency of occurrence statistics exist.
            x = _single(double_byte_char_count) / 4
            max_val = math.log(x) if x > 0.0 else -math.inf  # Math.Log(0) is -Infinity
            if max_val == 0.0:
                scale_factor = math.inf  # 90.0 / 0.0 in C# is Infinity
            else:
                scale_factor = 90.0 / max_val
            confidence = _to_int32(math.log(common_char_count + 1) * scale_factor + 10)
            confidence = min(confidence, 100)

        return confidence