from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.drawing.hslcolor import HSLColor
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.nrx.wordcolors.word97color import Word97Color
    from aspose.words_foss.model.nrx.wordcolors import wordxpcolor
else:
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HSLColor = _lazy_import(globals(), 'HSLColor', 'aspose.foundation.drawing.hslcolor', 'HSLColor')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    Word97Color = _lazy_import(globals(), 'Word97Color', 'aspose.words_foss.model.nrx.wordcolors.word97color', 'Word97Color')
    wordxpcolor = _lazy_import(globals(), 'wordxpcolor', 'aspose.words_foss.model.nrx.wordcolors', 'wordxpcolor')

__word_97_color_map: list[int] = []


def _static_init() -> None:
    global __word_97_color_map
    __word_97_color_map = [
    -16777216, 0, 16711680, 16776960, 65280, 16711935, 255, 65535, 16777215, 8388608, 8421376,
    32768, 8388736, 128, 32896, 8421504, 12632256,
]


def color_to_color_ref(color: DrColor) -> int:
    if color.is_empty:
        return 0xFF000000

    # WORDSNET-13087 fAuto MUST be 0 at least for shading. Otherwise Word shows error message and unable to load complete document.
    return (color.r | (color.g << 8) | (color.b << 16)) & 0xFFFFFFFF


def color_to_word_97_color(color: DrColor) -> Word97Color:
    return word_xp_color_to_word_97_color(color_to_word_xp_color(color))


def color_to_word_xp_color(color: DrColor) -> int:
    result = 0
    result |= color.r
    result |= (color.g << 8)
    result |= (color.b << 16)
    # Convert alpha into transparency.
    result |= ((~color.a) << 24)
    # Wrap to a signed 32-bit int, as C# does.
    return ((result + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def ext_color_modifier_to_mso_record(modifier: int) -> int:
    # Checks whether the value is within the allowed tint range.
    if 0 <= modifier < 256:
        # Returns the tint modifier value with the required MSOTINT and MSOTINTSHADE flags.
        return ((modifier | 0x1000) << 16) | 0x02F4

    # Checks whether the value is within the allowed shade range.
    if -256 < modifier < 0:
        # Returns the shade modifier value with the required MSOSHADE and MSOTINTSHADE flags.
        return (((-modifier) | 0x1000) << 16) | 0x01F4

    return 0


def mso_record_to_ext_color_modifier(value: int) -> int:
    # Checks MSOTINTSHADE flags.
    if ((value >> 24) == 0x10) and ((value & 0xFF) == 0xF4):
        # Returns the modifier as a positive value if MSOTINT flag is set, and as a negative one otherwise.
        if (value & 0xFFFF) == 0x02F4:
            return (value >> 16) & 0xFF
        return -((value >> 16) & 0xFF)

    return 0


def word_97_color_to_color(word97Color: Word97Color) -> DrColor:
    return word_xp_color_to_color(word_97_color_to_word_xp_color(word97Color))


def word_97_color_to_word_xp_color(word97Color: Word97Color) -> int:
    # Sometimes in documents I encounter colors which are out of Word97Color range,
    # I convert these to Automatic.
    index = int(word97Color)
    if index < len(__word_97_color_map):
        if index < 0:
            raise IndexOutOfRangeException()
        return __word_97_color_map[index]
    return wordxpcolor.Auto


def word_xp_color_to_color(officeXPColor: int) -> DrColor:
    r = officeXPColor & 0xFF
    g = (officeXPColor >> 8) & 0xFF
    b = (officeXPColor >> 16) & 0xFF
    t = (officeXPColor >> 24) & 0xFF
    # It looks like in Word file it is transparency,
    # but in windows it is alpha, so I need to invert it.
    a = (~t) & 0xFF
    return DrColor(a, r, g, b)


def word_xp_color_to_word_97_color(wordXPColor: int) -> Word97Color:
    if wordXPColor == wordxpcolor.Auto:
        # Special case for the Auto color.
        return Word97Color.Auto

    # Perform color matching.
    best_delta = 1.7976931348623157e308
    best_word_97_color = Word97Color.Black
    for i in range(len(__word_97_color_map)):
        cur_delta = HSLColor.color_diff(__word_97_color_map[i], wordXPColor)
        if cur_delta <= best_delta:
            best_word_97_color = Word97Color(i)
            best_delta = cur_delta
    return best_word_97_color


_static_init()