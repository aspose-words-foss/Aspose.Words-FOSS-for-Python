from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fonts.fontfamily import FontFamily
    from aspose.words_foss.model.footnotes.footnoteseparatortype import FootnoteSeparatorType
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    FontFamily = _lazy_import(globals(), 'FontFamily', 'aspose.words_foss.model.fonts.fontfamily', 'FontFamily')
    FootnoteSeparatorType = _lazy_import(globals(), 'FootnoteSeparatorType', 'aspose.words_foss.model.footnotes.footnoteseparatortype', 'FootnoteSeparatorType')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')

__static_init_1_arg_1: list[int] = [0, 1, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27]
__static_init_1_arg_0: list[str] = [
    'none', 'single', 'thick', 'double', 'dotted', 'dashed', 'dot-dash', 'dot-dot-dash', 'triple',
    'thin-thick-small-gap', 'thick-thin-small-gap', 'thin-thick-thin-small-gap',
    'thin-thick-medium-gap', 'thick-thin-medium-gap', 'thin-thick-thin-medium-gap',
    'thin-thick-large-gap', 'thick-thin-large-gap', 'thin-thick-thin-large-gap', 'wave',
    'double-wave', 'dash-small-gap', 'dash-dot-stroked', 'three-d-emboss', 'three-d-engrave',
    'outset', 'inset',
]
__static_init_2_arg_1: list[int] = [
    64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87,
    88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108,
    109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127,
    128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146,
    147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165,
    166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 178, 177, 179, 180, 181, 182, 183, 184,
    185, 186, 187, 188, 189, 190, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203,
    204, 205, 206, 207, 208, 209, 210, 211, 212, 213, 214, 215, 216, 217, 218, 219, 220, 221, 222,
    223, 224, 225, 226, 227,
]
__static_init_2_arg_0: list[str] = [
    'apples', 'arched-scallops', 'baby-pacifier', 'baby-rattle', 'balloons-3-colors',
    'balloons-hot-air', 'basic-black-dashes', 'basic-black-dots', 'basic-black-squares',
    'basic-thin-lines', 'basic-white-dashes', 'basic-white-dots', 'basic-white-squares',
    'basic-wide-inline', 'basic-wide-midline', 'basic-wide-outline', 'bats', 'birds',
    'birds-flight', 'cabins', 'cake-slice', 'candy-corn', 'celtic-knotwork', 'certificate-banner',
    'chain-link', 'champagne-bottle', 'checked-bar-black', 'checked-bar-color', 'checkered',
    'christmas-tree', 'circles-lines', 'circles-rectangles', 'classical-wave', 'clocks', 'compass',
    'confetti', 'confetti-grays', 'confetti-outline', 'confetti-streamers', 'confetti-white',
    'corner-triangles', 'coupon-cutout-dashes', 'coupon-cutout-dots', 'crazy-maze',
    'creatures-butterfly', 'creatures-fish', 'creatures-insects', 'creatures-lady-bug',
    'cross-stitch', 'cup', 'deco-arch', 'deco-arch-color', 'deco-blocks', 'diamonds-gray',
    'double-d', 'double-diamonds', 'earth-1', 'earth-2', 'eclipsing-squares-1',
    'eclipsing-squares-2', 'eggs-black', 'fans', 'film', 'firecrackers', 'flowers-block-print',
    'flowers-daisies', 'flowers-modern-1', 'flowers-modern-2', 'flowers-pansy', 'flowers-red-rose',
    'flowers-roses', 'flowers-teacup', 'flowers-tiny', 'gems', 'gingerbread-man', 'gradient',
    'handmade-1', 'handmade-2', 'heart-balloon', 'heart-gray', 'hearts', 'heebie-jeebies', 'holly',
    'house-funky', 'hypnotic', 'ice-cream-cones', 'light-bulb', 'lightning-1', 'lightning-2',
    'map-pins', 'maple-leaf', 'maple-muffins', 'marquee', 'marquee-toothed', 'moons', 'mosaic',
    'music-notes', 'northwest', 'ovals', 'packages', 'palms-black', 'palms-color', 'paper-clips',
    'papyrus', 'party-favor', 'party-glass', 'pencils', 'people', 'people-waving', 'people-hats',
    'poinsettias', 'postage-stamp', 'pumpkin-1', 'push-pin-note-1', 'push-pin-note-2', 'pyramids',
    'pyramids-above', 'quadrants', 'rings', 'safari', 'sawtooth', 'sawtooth-gray', 'scared-cat',
    'seattle', 'shadowed-squares', 'sharks-teeth', 'shorebird-tracks', 'skyrocket',
    'snowflake-fancy', 'snowflakes', 'sombrero', 'southwest', 'stars', 'stars-top', 'stars-3d',
    'stars-black', 'stars-shadowed', 'sun', 'swirligig', 'torn-paper', 'torn-paper-black', 'trees',
    'triangle-party', 'triangles', 'tribal-1', 'tribal-2', 'tribal-3', 'tribal-4', 'tribal-5',
    'tribal-6', 'twisted-lines-1', 'twisted-lines-2', 'vine', 'waveline', 'weaving-angles',
    'weaving-braid', 'weaving-ribbon', 'weaving-strips', 'white-flowers', 'woodwork', 'x-illusions',
    'zany-triangles', 'zig-zag', 'zig-zag-stitch',
]
__static_init_3_arg_1: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25,
    26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 56, 58, 59, 255, 57,
    45, 47, 46, 48, 49, 50, 51, 52, 53, 54, 55,
]
__static_init_3_arg_0: list[str] = [
    'decimal', 'upper-roman', 'lower-roman', 'upper-letter', 'lower-letter', 'ordinal',
    'cardinal-text', 'ordinal-text', 'hex', 'chicago', 'ideograph-digital', 'japanese-counting',
    'aiueo', 'iroha', 'decimal-full-width', 'decimal-half-width', 'japanese-legal',
    'japanese-digital-ten-thousand', 'decimal-enclosed-circle', 'decimal-full-width2',
    'aiueo-full-width', 'iroha-full-width', 'decimal-zero', 'bullet', 'ganada', 'chosung',
    'decimal-enclosed-fullstop', 'decimal-enclosed-paren', 'decimal-enclosed-circle-chinese',
    'ideograph-enclosed-circle', 'ideograph-traditional', 'ideograph-zodiac',
    'ideograph-zodiac-traditional', 'taiwanese-counting', 'ideograph-legal-traditional',
    'taiwanese-counting-thousand', 'taiwanese-digital', 'chinese-counting',
    'chinese-legal-simplified', 'chinese-counting-thousand', 'chinese-not-impl', 'korean-digital',
    'korean-counting', 'korean-legal', 'korean-digital2', 'vietnamese-counting', 'russian-lower',
    'russian-upper', 'none', 'number-in-dash', 'hebrew-1', 'hebrew-2', 'arabic-alpha',
    'arabic-abjad', 'hindi-vowels', 'hindi-consonants', 'hindi-numbers', 'hindi-counting',
    'thai-letters', 'thai-numbers', 'thai-counting',
]

__font_family_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__number_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__line_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__style_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__footnote_separator_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__endnote_separator_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    # It seems that all border styles that are available via Borders and Shading menu in MS Word 2003 are here.
    for table_index in range(len(__static_init_1_arg_0)):
        __line_style_map.add_entry(__static_init_1_arg_0[table_index], __static_init_1_arg_1[table_index])
    # page border art
    for table_index in range(len(__static_init_2_arg_0)):
        __line_style_map.add_entry(__static_init_2_arg_0[table_index], __static_init_2_arg_1[table_index])

    for table_index in range(len(__static_init_3_arg_0)):
        __number_style_map.add_entry(__static_init_3_arg_0[table_index], __static_init_3_arg_1[table_index])

    __style_type_map.add_entry("paragraph", int(StyleType.Paragraph))
    __style_type_map.add_entry("character", int(StyleType.Character))
    __style_type_map.add_entry("table", int(StyleType.Table))
    __style_type_map.add_entry("list", int(StyleType.List))

    __font_family_map.add_entry("Auto", int(FontFamily.Auto))
    __font_family_map.add_entry("Decorative", int(FontFamily.Decorative))
    __font_family_map.add_entry("Modern", int(FontFamily.Modern))
    __font_family_map.add_entry("Roman", int(FontFamily.Roman))
    __font_family_map.add_entry("Script", int(FontFamily.Script))
    __font_family_map.add_entry("Swiss", int(FontFamily.Swiss))

    __footnote_separator_type_map.add_entry("normal", -1)
    __footnote_separator_type_map.add_entry("separator", int(FootnoteSeparatorType.FootnoteSeparator))
    __footnote_separator_type_map.add_entry("continuation-separator", int(FootnoteSeparatorType.FootnoteContinuationSeparator))
    __footnote_separator_type_map.add_entry("continuation-notice", int(FootnoteSeparatorType.FootnoteContinuationNotice))

    __endnote_separator_type_map.add_entry("normal", -1)
    __endnote_separator_type_map.add_entry("separator", int(FootnoteSeparatorType.EndnoteSeparator))
    __endnote_separator_type_map.add_entry("continuation-separator", int(FootnoteSeparatorType.EndnoteContinuationSeparator))
    __endnote_separator_type_map.add_entry("continuation-notice", int(FootnoteSeparatorType.EndnoteContinuationNotice))


def font_family_to_wml(value: FontFamily) -> str:
    return __font_family_map.get_value(int(value), "")


def footnote_separator_type_to_wml(value: FootnoteSeparatorType, isEndnote: bool) -> str:
    string_map = __endnote_separator_type_map if isEndnote else __footnote_separator_type_map
    return string_map.get_value(int(value), "")


def line_style_to_wml(value: LineStyle) -> str:
    # MS Word converts this line style to 'none' in my test.
    # I still think we should convert it to 'single'.
    if value == LineStyle.Hairline:
        return "single"
    return __line_style_map.get_value(int(value), "none")


def number_style_to_wml(value: NumberStyle) -> str:
    return __number_style_map.get_value(int(value), "")


def style_type_to_wml(value: StyleType) -> str:
    return __style_type_map.get_value(int(value), "paragraph")


def wml_to_font_family(value: str) -> FontFamily:
    return FontFamily(__font_family_map.get_value(value, int(FontFamily.Auto)))


def wml_to_footnote_separator_type(value: str, isEndnote: bool) -> FootnoteSeparatorType:
    string_map = __endnote_separator_type_map if isEndnote else __footnote_separator_type_map
    return FootnoteSeparatorType(string_map.get_value(value, -1))


def wml_to_line_style(value: str) -> LineStyle:
    return LineStyle(__line_style_map.get_value(value, int(LineStyle.None_)))


def wml_to_number_style(value: str) -> NumberStyle:
    return NumberStyle(__number_style_map.get_value(value, int(NumberStyle.Arabic)))


def wml_to_style_type(value: str) -> StyleType:
    return StyleType(__style_type_map.get_value(value, int(StyleType.Paragraph)))


_static_init()