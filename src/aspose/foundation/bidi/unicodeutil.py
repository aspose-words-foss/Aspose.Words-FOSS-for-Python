from typing import overload

from aspose.foundation.bidi import bidicharactermirrorresolver
from aspose.foundation.bidi.unicodeblocks import UnicodeBlocks
from dotnet.encoding import StringBuilder
from dotnet.exceptions import ArgumentNullException, ArgumentOutOfRangeException

ReplacementChar: str = "\ufffd"
__lead_surrogate_min_value: int = 0xD800
__lead_surrogate_max_value: int = 0xDBFF
__tail_surrogate_min_value: int = 0xDC00
__tail_surrogate_max_value: int = 0xDFFF
__supplementary_min_value: int = 0x10000
__supplementary_max_value: int = 0x10FFFF
__unicode_block_starts: list[int] = [
    0, 128, 256, 384, 592, 688, 768, 880, 1024, 1280, 1328, 1424, 1536, 1792, 1872, 1920, 1984,
    2048, 2112, 2208, 2304, 2432, 2560, 2688, 2816, 2944, 3072, 3200, 3328, 3456, 3584, 3712, 3840,
    4096, 4256, 4352, 4608, 4992, 5024, 5120, 5760, 5792, 5888, 5920, 5952, 5984, 6016, 6144, 6320,
    6400, 6480, 6528, 6624, 6656, 6688, 6832, 6912, 7040, 7104, 7168, 7248, 7360, 7376, 7424, 7552,
    7616, 7680, 7936, 8192, 8304, 8352, 8400, 8448, 8528, 8592, 8704, 8960, 9216, 9280, 9312, 9472,
    9600, 9632, 9728, 9984, 10176, 10224, 10240, 10496, 10624, 10752, 11008, 11264, 11360, 11392,
    11520, 11568, 11648, 11744, 11776, 11904, 12032, 12272, 12288, 12352, 12448, 12544, 12592,
    12688, 12704, 12736, 12784, 12800, 13056, 13312, 19904, 19968, 40960, 42128, 42192, 42240,
    42560, 42656, 42752, 42784, 43008, 43056, 43072, 43136, 43232, 43264, 43312, 43360, 43392,
    43488, 43520, 43616, 43648, 43744, 43776, 43824, 43888, 43968, 44032, 55216, 55296, 56192,
    56320, 57344, 63744, 64256, 64336, 65024, 65040, 65056, 65072, 65104, 65136, 65280, 65520,
    65536, 65664, 65792, 65856, 65936, 66000, 66176, 66208, 66272, 66304, 66352, 66384, 66432,
    66464, 66560, 66640, 66688, 66816, 66864, 67072, 67584, 67648, 67680, 67712, 67808, 67840,
    67872, 67968, 68000, 68096, 68192, 68224, 68288, 68352, 68416, 68448, 68480, 68608, 68736,
    69216, 69632, 69760, 69840, 69888, 69968, 70016, 70112, 70144, 70272, 70320, 70400, 70784,
    71040, 71168, 71296, 71424, 71840, 72384, 73728, 74752, 74880, 77824, 82944, 92160, 92736,
    92880, 92928, 93952, 110592, 113664, 113824, 118784, 119040, 119296, 119552, 119648, 119808,
    120832, 124928, 126464, 126976, 127024, 127136, 127232, 127488, 127744, 128512, 128592, 128640,
    128768, 128896, 129024, 129280, 131072, 173824, 177984, 178208, 194560, 917504, 917760, 983040,
    1048576,
]


def _is_lead(unit: int) -> bool:
    return __lead_surrogate_min_value <= unit <= __lead_surrogate_max_value


def _is_tail(unit: int) -> bool:
    return __tail_surrogate_min_value <= unit <= __tail_surrogate_max_value


def _is_pair_at(units: list[int], position: int) -> bool:
    return _is_lead(units[position]) and position + 1 < len(units) and _is_tail(units[position + 1])


def _combine(lead: int, tail: int) -> int:
    return ((lead - __lead_surrogate_min_value) * (1 << 10)
            + (tail - __tail_surrogate_min_value) + __supplementary_min_value)


def _utf16_units(s: str) -> list[int]:
    # The UTF-16 code units of s, which is what C# counts and indexes.
    units: list[int] = []
    for c in s:
        code = ord(c)
        if code >= __supplementary_min_value:
            offset = code - __supplementary_min_value
            units.append(__lead_surrogate_min_value + offset // (1 << 10))
            units.append(__tail_surrogate_min_value + offset % (1 << 10))
        else:
            units.append(code)
    return units


def _from_utf16_units(units: list[int]) -> str:
    chars: list[str] = []
    i = 0
    while i < len(units):
        if _is_pair_at(units, i):
            chars.append(chr(_combine(units[i], units[i + 1])))
            i += 2
        else:
            chars.append(chr(units[i]))
            i += 1
    return "".join(chars)


def append_utf_32(sb: StringBuilder, utf32Char: int) -> None:
    if not is_valid_utf_32(utf32Char):
        raise ArgumentOutOfRangeException("utf32Char")
    if is_supplementary_planes_character(utf32Char):
        offset = utf32Char - __supplementary_min_value
        lead_surrogate = chr((offset // (1 << 10) + __lead_surrogate_min_value) & 0xFFFF)
        tail_surrogate = chr((offset % (1 << 10) + __tail_surrogate_min_value) & 0xFFFF)
        sb.append(lead_surrogate)
        sb.append(tail_surrogate)
    else:
        sb.append(chr(utf32Char & 0xFFFF))


def convert_from_utf_32(utf32Char: int) -> str:
    if not is_valid_utf_32(utf32Char):
        raise ArgumentOutOfRangeException("utf32Char")
    if is_supplementary_planes_character(utf32Char):
        # The surrogate pair of C# is one character of the text.
        return chr(utf32Char)
    return chr(utf32Char & 0xFFFF)


@overload
def convert_to_utf_32(leadSurrogate: str, tailSurrogate: str, /) -> int: ...
@overload
def convert_to_utf_32(s: str, position: int, /) -> int: ...
def convert_to_utf_32(leadSurrogate: str, tailSurrogate: str | int, /) -> int:
    if isinstance(tailSurrogate, int):
        # ConvertToUtf32(string s, int position)
        s = leadSurrogate
        position = tailSurrogate
        if s is None:
            raise ArgumentNullException("s")
        units = _utf16_units(s)
        if position < 0 or position >= len(units):
            raise ArgumentOutOfRangeException("position")
        # A valid surrogate pair found. It is a character from one of the Supplementary Planes.
        if _is_pair_at(units, position):
            return _combine(units[position], units[position + 1])
        # No valid surrogate pair found. It is a character from the Basic Multilingual Plane or a broken pair.
        return units[position]
    # ConvertToUtf32(char leadSurrogate, char tailSurrogate)
    if not is_lead_surrogate(leadSurrogate):
        raise ArgumentOutOfRangeException("leadSurrogate")
    if not is_tail_surrogate(tailSurrogate):
        raise ArgumentOutOfRangeException("tailSurrogate")
    return _combine(ord(leadSurrogate), ord(tailSurrogate))


def get_len_from_utf_32(utf32Char: int) -> int:
    if not is_valid_utf_32(utf32Char):
        raise ArgumentOutOfRangeException("utf32Char")
    return 2 if is_supplementary_planes_character(utf32Char) else 1


def get_unicode_block(utf32Char: int) -> UnicodeBlocks:
    # This algorithm is adopted from the .NET BinarySearch function.
    lo = 0
    hi = len(__unicode_block_starts)
    while lo <= hi:
        i = (lo + hi) >> 1
        start = __unicode_block_starts[i]
        end = __unicode_block_starts[i + 1] if (i + 1) < len(__unicode_block_starts) else 2147483647
        if utf32Char < start:
            # Position is before, make next iteration to look closer to the beginning.
            hi = i - 1
        elif utf32Char >= end:
            # Position is after, make next iteration to look close to the end.
            lo = i + 1
        else:
            # Return position.
            return UnicodeBlocks(i)
    return UnicodeBlocks.NoBlock


def is_arabic_character(utf32Char: int) -> bool:
    return ((0x0600 <= utf32Char <= 0x06FF) or (0x0750 <= utf32Char <= 0x077F)
            or (0x0780 <= utf32Char <= 0x07BF)  # Thaana Unicode block
            or (0x08A0 <= utf32Char <= 0x08FF) or (0xFB50 <= utf32Char <= 0xFDFF)
            or (0xFE70 <= utf32Char <= 0xFEFF))


def is_ethiopic_character(utf32Char: int) -> bool:
    return 0x1200 <= utf32Char <= 0x137F


def is_lead_surrogate(utf16Char: str) -> bool:
    return _is_lead(ord(utf16Char))


def is_mongolian_character(utf32Char: int) -> bool:
    return 0x1800 <= utf32Char <= 0x18FF


def is_pua_character(utf32Char: int) -> bool:
    # Unicode provides three blocks of private use characters: one primary and two supplimentary.
    return ((0xE000 <= utf32Char <= 0xF8FF) or (0xF0000 <= utf32Char <= 0xFFFFD)
            or (0x100000 <= utf32Char <= 0x10FFFD))


def is_runic_character(utf32Char: int) -> bool:
    return 0x16A0 <= utf32Char <= 0x16FF


def is_supplementary_planes_character(utf32Char: int) -> bool:
    return __supplementary_min_value <= utf32Char <= __supplementary_max_value


@overload
def is_surrogate(utf16Char: str, /) -> bool: ...
@overload
def is_surrogate(utf32Char: int, /) -> bool: ...
def is_surrogate(utf16Char: str | int, /) -> bool:
    utf32Char = ord(utf16Char) if isinstance(utf16Char, str) else utf16Char
    return __lead_surrogate_min_value <= utf32Char <= __tail_surrogate_max_value


def is_surrogate_pair(s: str, position: int) -> bool:
    if s is None:
        raise ArgumentNullException("s")
    units = _utf16_units(s)
    if position < 0 or position >= len(units):
        raise ArgumentOutOfRangeException("position")
    return _is_pair_at(units, position)


def is_tail_surrogate(utf16Char: str) -> bool:
    return _is_tail(ord(utf16Char))


def is_thai_character(utf32Char: int) -> bool:
    return 0x0E00 <= utf32Char <= 0x0E7F


def is_valid_utf_32(utf32Char: int) -> bool:
    # WORDSNET-11210 Currently StringUtf32Enumerator passes broken surrogates as is. I.e. it may return a surrogate
    # as an UTF-32 character. Thus we should consider them as valid UTF-32 chars.
    return 0 <= utf32Char <= __supplementary_max_value


def mirror_characters(text: str) -> str:
    # The fast path. In most cases, text does not contain any characters that need mirroring and the text itself
    # is the mirroring result.
    units = _utf16_units(text)
    mirrored = [ord(bidicharactermirrorresolver.get_bidi_character_mirror(chr(unit))) for unit in units]
    if mirrored == units:
        return text
    # The slow path. One or more characters need mirroring and we have to create a new string for mirrored text.
    return _from_utf16_units(mirrored)


def reverse_string(s: str) -> str:
    # Special cases. No need to reverse anything.
    if s is None:
        return s
    units = _utf16_units(s)
    if len(units) <= 1:
        return s
    # First, simply reverse all UTF-16 characters.
    result = units[::-1]
    # Check if we've reversed any surrogate pairs during the previous step, and restore them.
    # No need to check the last character, because it doesn't have a pair.
    i = 0
    while i < len(result) - 1:
        # Check if two characters (the current one and the one after it) are surrogates in the wrong order:
        # tail before lead.
        if _is_tail(result[i]) and _is_lead(result[i + 1]):
            # Reverse the pair of surrogate characters.
            result[i], result[i + 1] = result[i + 1], result[i]
            # We've just also processed the character after the current one (the lead surrogate), so we need to
            # move one character further.
            i += 1
        i += 1
    return _from_utf16_units(result)


def trim_from_terminating_null(str: str) -> str:
    null_index = str.find("\x00")
    return str if null_index < 0 else str[:null_index]