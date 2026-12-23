from __future__ import annotations
import math
import struct

from aspose.foundation.charset.charsetrecognizer import CharsetRecognizer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.charset.charsetmatch import CharsetMatch
else:
    CharsetMatch = _lazy_import(globals(), 'CharsetMatch', 'aspose.foundation.charset.charsetmatch', 'CharsetMatch')


def _single(value: float) -> float:
    # Rounds to the nearest IEEE single, as C# float arithmetic does.
    return struct.unpack('<f', struct.pack('<f', value))[0]


def _int_from_single(value: float) -> int:
    # C# (int) of a float: truncates toward zero, saturates, and NaN gives 0.
    if math.isnan(value):
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


class CharsetUTF7Recognizer(CharsetRecognizer):

    class DataIterator:

        def __init__(self, detector: 'CharsetDetector') -> None:
            self.__detector: 'CharsetDetector' = detector
            self.__byte_index: int = 0
            self.__total_bytes: int = 0

        def get_total_bytes(self) -> int:
            return self.__total_bytes

        def next_byte(self) -> int:
            if self.__byte_index >= self.__detector.get_input_len():
                return -1
            self.__total_bytes += 1
            value = self.__detector.get_input_bytes()[self.__byte_index] & 0xFF
            self.__byte_index += 1
            return value

    def get_name(self) -> str:
        return "UTF-7"

    def match_(self, det: 'CharsetDetector') -> CharsetMatch:
        has_bom = False
        input_bytes = det.get_raw_input()

        if (det.get_raw_length() >= 3 and input_bytes[0] == 0x2B
                and input_bytes[1] == 0x2F and input_bytes[2] == 0x76):
            has_bom = True

        num_valid_base64_encoded_strings = 0
        num_invalid_base64_strings = 0
        prohibited_chars = 0
        num_invalid = 0
        num_valid = 0
        num_potential_issues = 0

        it = CharsetUTF7Recognizer.DataIterator(det)
        b = it.next_byte()
        while b >= 0:
            if self.is_prohibited(b):
                prohibited_chars += 1
            # RULE2, Set B. +Base64String-|CR|LF, also +-
            elif b == ord('+'):
                if self.is_base_64_encoded(it):
                    num_valid_base64_encoded_strings += 1
                else:
                    num_invalid_base64_strings += 1
            else:
                if self.is_utf_7_alphabet(b):  # RULE1, Set D
                    num_valid += 1
                elif self.is_set_0(b):  # RULE1, Set 0
                    num_potential_issues += 1
                elif self.is_white_space(b):  # RULE 3, CR, LF etc.
                    num_valid += 1
                else:
                    num_invalid += 1
            b = it.next_byte()

        total_valid = num_valid_base64_encoded_strings + num_valid
        total_invalid = num_invalid + num_invalid_base64_strings
        # (int)(((float)totalInvalid / total) * 100): C# float arithmetic, single precision
        numerator = _single(float(total_invalid))
        denominator = _single(float(it.get_total_bytes()))
        if denominator == 0.0:
            ratio = math.nan if numerator == 0.0 else math.inf
        else:
            ratio = _single(numerator / denominator)
        invalid_percentage = _int_from_single(_single(ratio * 100.0))
        confidence = 0

        if has_bom and total_invalid == 0:
            confidence = 100
        elif has_bom and total_valid > (total_invalid * 10):
            confidence = 80
        # no bom and no encoded sequences most likely it is not UTF-7
        elif not has_bom and num_valid_base64_encoded_strings == 0:
            confidence = 0  # use UTF-16
        elif total_valid > 3 and num_valid_base64_encoded_strings > 3 and total_invalid == 0:
            confidence = 100
        elif invalid_percentage > 30:  # too many invalid characters most likely it is not UTF-7
            confidence = 10
        elif num_valid > 3 and num_valid_base64_encoded_strings > 3:
            # WORDSNET-24468 Decrease base confidence from 80 to 50 to give more chances for other encodings.
            confidence = 50 - invalid_percentage

        # if there are prohibited chars then it could be mistake but also could be another encoding.
        confidence -= prohibited_chars * 10
        # if there are lots of <>/ etc then probably it is markup language. Use another encoding then
        confidence -= num_potential_issues * 10

        if confidence <= 0:
            return None
        return CharsetMatch(self, confidence)

    @staticmethod
    def is_prohibited(b: int) -> bool:
        return b == ord('=') or b == ord('\\') or b == ord('~')

    @staticmethod
    def is_base_64(b: int) -> bool:
        # plus non-printing
        return (
            (b >= ord('A') and b <= ord('Z'))
            or (b >= ord('a') and b <= ord('z'))
            or (b >= ord('0') and b <= ord('9'))
            or (b == ord('+') or b == ord('\\'))
            or (b == ord('~'))
            or (b >= 0 and b <= 8)
            or (b == 11 or b == 12 or b == 127)
            or (b >= 14 and b <= 31)
        )

    @staticmethod
    def is_base_64_encoded(dataIterator: 'CharsetUTF7Recognizer.DataIterator') -> bool:
        b = dataIterator.next_byte()
        while b >= 0:
            if b == ord('-') or b == ord('\n') or b == ord('\r'):
                break
            if not CharsetUTF7Recognizer.is_base_64(b):
                return False
            b = dataIterator.next_byte()
        return True

    @staticmethod
    def is_set_0(b: int) -> bool:
        # "\" and "~" are omitted
        return b in (
            ord('!'), ord('"'), ord('#'), ord('$'), ord('%'), ord('&'), ord('*'),
            ord(';'), ord('<'), ord('='), ord('>'), ord('@'), ord('['), ord(']'),
            ord('^'), ord('_'), ord("'"), ord('{'), ord('|'), ord('}'),
        )

    @staticmethod
    def is_utf_7_alphabet(b: int) -> bool:
        # set D; + and = omitted
        return (
            (b >= ord('A') and b <= ord('Z'))
            or (b >= ord('a') and b <= ord('z'))
            or (b >= ord('0') and b <= ord('9'))
            or b in (ord("'"), ord('('), ord(')'), ord(','), ord('-'), ord('.'),
                     ord('/'), ord(':'), ord('?'))
        )

    @staticmethod
    def is_white_space(b: int) -> bool:
        return b == ord('\r') or b == ord('\t') or b == ord('\n') or b == ord(' ')