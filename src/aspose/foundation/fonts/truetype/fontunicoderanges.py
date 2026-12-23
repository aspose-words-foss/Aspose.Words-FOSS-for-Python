from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')


class FontUnicodeRanges:
    Empty: FontUnicodeRanges
    RangeCodes: list[int] = [
    0, 127, 128, 255, 256, 383, 384, 591, 592, 687, 688, 767, 768, 879, 880, 1023, 1024, 1279, 1280,
    1327, 1328, 1423, 1424, 1535, 1536, 1791, 1792, 1871, 1872, 1919, 1920, 1983, 1984, 2047, 2304,
    2431, 2432, 2559, 2560, 2687, 2688, 2815, 2816, 2943, 2944, 3071, 3072, 3199, 3200, 3327, 3328,
    3455, 3456, 3583, 3584, 3711, 3712, 3839, 3840, 4095, 4096, 4255, 4256, 4351, 4352, 4607, 4608,
    4991, 4992, 5023, 5024, 5119, 5120, 5759, 5760, 5791, 5792, 5887, 5888, 5919, 5920, 5951, 5952,
    5983, 5984, 6015, 6016, 6143, 6144, 6319, 6400, 6479, 6480, 6527, 6528, 6623, 6624, 6655, 6656,
    6687, 6912, 7039, 7040, 7103, 7168, 7247, 7248, 7295, 7424, 7551, 7552, 7615, 7616, 7679, 7680,
    7935, 7936, 8191, 8192, 8303, 8304, 8351, 8352, 8399, 8400, 8447, 8448, 8527, 8528, 8591, 8592,
    8703, 8704, 8959, 8960, 9215, 9216, 9279, 9280, 9311, 9312, 9471, 9472, 9599, 9600, 9631, 9632,
    9727, 9728, 9983, 9984, 10175, 10176, 10223, 10224, 10239, 10240, 10495, 10496, 10623, 10624,
    10751, 10752, 11007, 11008, 11263, 11264, 11359, 11360, 11391, 11392, 11519, 11520, 11567,
    11568, 11647, 11648, 11743, 11744, 11775, 11776, 11903, 11904, 12031, 12032, 12255, 12272,
    12287, 12288, 12351, 12352, 12447, 12448, 12543, 12544, 12591, 12592, 12687, 12688, 12703,
    12704, 12735, 12736, 12783, 12784, 12799, 12800, 13055, 13056, 13311, 13312, 19903, 19904,
    19967, 19968, 40959, 40960, 42127, 42128, 42191, 42240, 42559, 42560, 42655, 42752, 42783,
    42784, 43007, 43008, 43055, 43072, 43135, 43136, 43231, 43264, 43311, 43312, 43359, 43520,
    43615, 44032, 55215, 55296, 57343, 57344, 63743, 63744, 64255, 64256, 64335, 64336, 65023,
    65024, 65039, 65040, 65055, 65056, 65071, 65072, 65103, 65104, 65135, 65136, 65279, 65280,
    65519, 65520, 65535, 65536, 65663, 65664, 65791, 65792, 65855, 65856, 65935, 65936, 65999,
    66000, 66047, 66176, 66207, 66208, 66271, 66304, 66351, 66352, 66383, 66432, 66463, 66464,
    66527, 66560, 66639, 66640, 66687, 66688, 66735, 67584, 67647, 67840, 67871, 67872, 67903,
    68096, 68191, 73728, 74751, 74752, 74879, 118784, 119039, 119040, 119295, 119296, 119375,
    119552, 119647, 119648, 119679, 119808, 120831, 126976, 127023, 127024, 127135, 131072, 173791,
    194560, 195103, 917504, 917631, 917760, 917999, 1044480, 1048573, 1048576, 1114109,
]
    RangeBitPositions: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 9, 9, 10, 11, 13, 71, 13, 72, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23,
    73, 24, 25, 70, 74, 26, 28, 75, 75, 76, 77, 78, 79, 84, 84, 84, 84, 80, 81, 93, 94, 95, 80, 96,
    27, 112, 113, 114, 4, 4, 6, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45,
    46, 47, 38, 37, 82, 37, 38, 38, 37, 97, 29, 8, 26, 98, 75, 9, 31, 59, 59, 59, 48, 49, 50, 51,
    52, 59, 51, 61, 50, 54, 55, 59, 99, 59, 83, 83, 12, 9, 5, 29, 100, 53, 115, 116, 117, 118, 56,
    57, 60, 61, 62, 63, 91, 65, 64, 65, 66, 67, 68, 69, 101, 101, 101, 102, 119, 120, 121, 121, 85,
    86, 103, 104, 87, 105, 106, 107, 58, 121, 108, 110, 110, 88, 88, 88, 109, 111, 89, 122, 122, 59,
    61, 92, 91, 90, 90,
]

    @overload
    def __init__(self, range1: int, range2: int, range3: int, range4: int, /) -> None: ...
    @overload
    def __init__(self, bytes: list[int], start: int, /) -> None: ...
    def __init__(self, range1: int | list[int], range2: int, range3: int = ..., range4: int = ..., /) -> None:
        if range3 is ...:
            data = range1
            start = range2

            def read_uint32(offset: int) -> int:
                if not 0 <= offset < len(data):
                    raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
                if offset > len(data) - 4:
                    raise ValueError("Destination array is not long enough to copy all the items in the collection. Check array index and length.")
                return data[offset] | (data[offset + 1] << 8) | (data[offset + 2] << 16) | (data[offset + 3] << 24)

            range1 = read_uint32(start)
            range2 = read_uint32(start + 4)
            range3 = read_uint32(start + 8)
            range4 = read_uint32(start + 12)
        self.__range_1: int = range1
        self.__range_2: int = range2
        self.__range_3: int = range3
        self.__range_4: int = range4

    @overload
    def equals(self, other: FontUnicodeRanges, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: FontUnicodeRanges | object, /) -> bool:
        if other is None:
            return False
        if other is self:
            return True
        if type(other) is not type(self):
            return False
        return (self.__range_1 == other.__range_1 and self.__range_2 == other.__range_2
                and self.__range_3 == other.__range_3 and self.__range_4 == other.__range_4)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    @staticmethod
    def find_bit_for_unicode_range(value: int) -> int:
        codes = FontUnicodeRanges.RangeCodes
        positions = FontUnicodeRanges.RangeBitPositions
        res = arrayutil.binary_search(codes, 0, len(codes), value)
        if res >= 0:
            bit_index = res // 2
            return positions[bit_index]
        index = ~res
        if index < len(codes):
            bit_index = index // 2
            is_even = index % 2 == 0
            is_in_hole_between_ranges = is_even and index > 0 and (codes[index] - codes[index - 1] > 1)
            if not is_in_hole_between_ranges:
                return positions[bit_index]
        return -1

    def get_hash_code(self) -> int:
        def to_int32(value: int) -> int:
            return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000

        hash_code = to_int32(self.__range_1)
        hash_code = to_int32(hash_code * 397) ^ to_int32(self.__range_2)
        hash_code = to_int32(hash_code * 397) ^ to_int32(self.__range_3)
        hash_code = to_int32(hash_code * 397) ^ to_int32(self.__range_4)
        return hash_code

    def is_char_in_functional_range(self, character: int) -> bool:
        bit_index = FontUnicodeRanges.find_bit_for_unicode_range(character)
        return self.is_range_functional(bit_index)

    def is_complex_script_supported(self) -> bool:
        # Check if the font supports Hebrew (11th bit) or Arabic (13th bit) Unicode ranges.
        # https://docs.microsoft.com/en-us/typography/opentype/spec/os2#ur
        return self.is_range_functional(11) or self.is_range_functional(13)

    def is_korean_or_japanese(self) -> bool:
        return self.is_range_functional(56) or self.is_range_functional(49)

    def is_range_functional(self, rangeBitIndex: int) -> bool:
        if rangeBitIndex == -1:
            return False
        if rangeBitIndex < 32:
            range_to_check = self.__range_1
        elif rangeBitIndex < 64:
            rangeBitIndex = rangeBitIndex - 32
            range_to_check = self.__range_2
        elif rangeBitIndex < 96:
            rangeBitIndex = rangeBitIndex - 64
            range_to_check = self.__range_3
        else:
            rangeBitIndex = rangeBitIndex - 96
            range_to_check = self.__range_4
        mask = 1 << (rangeBitIndex & 31)
        return (range_to_check & mask) == mask

    @property
    def range_1(self) -> int:
        return self.__range_1

    @property
    def range_2(self) -> int:
        return self.__range_2

    @property
    def range_3(self) -> int:
        return self.__range_3

    @property
    def range_4(self) -> int:
        return self.__range_4


FontUnicodeRanges.Empty = FontUnicodeRanges(0, 0, 0, 0)