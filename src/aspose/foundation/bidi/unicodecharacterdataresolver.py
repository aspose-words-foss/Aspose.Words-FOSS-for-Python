from aspose.foundation.bidi.unicodecharacterdataresolver_partial_part_1 import get_unicode_decomposition_mapping, init_unicode_canonical_classes, init_unicode_general_categories
from typing import overload

from aspose.foundation.bidi.bidicharactertype import BidiCharacterType
from aspose.foundation.bidi.bidichars import NotAChar
from dotnet.exceptions import ArgumentOutOfRangeException
from aspose.foundation.base.enumutilpal import get_effective_array_length
from aspose.foundation.collections.auto.intbigarray import IntBigArray
from aspose.foundation.collections.auto.inttochardictionary import IntToCharDictionary
from aspose.foundation.collections.auto.stringtochardictionary import StringToCharDictionary
from aspose.foundation.bidi.unicodecanonicalclass import UnicodeCanonicalClass
from aspose.foundation.bidi.unicodecharactercomposemap import UnicodeCharacterComposeMap
from aspose.foundation.bidi.unicodecharacterdecomposemap import get as get_decompose_map
from aspose.foundation.bidi.unicodecharacterdataresolver_partial_part_1 import init_unicode_canonical_classes, init_unicode_general_categories
from aspose.foundation.bidi.unicodedecompositiontype import UnicodeDecompositionType
from aspose.foundation.bidi.unicodegeneralcategory import UnicodeGeneralCategory

__canonical_class_chars: list[str] = [
    '̀', '́', '̂', '̃', '̄', '̅', '̆', '̇', '̈', '̉', '̊', '̋', '̌', '̍', '̎', '̏', '̐', '̑', '̒',
    '̓', '̔', '̕', '̖', '̗', '̘', '̙', '̚', '̛', '̜', '̝', '̞', '̟', '̠', '̡', '̢', '̣', '̤', '̥',
    '̦', '̧', '̨', '̩', '̪', '̫', '̬', '̭', '̮', '̯', '̰', '̱', '̲', '̳', '̴', '̵', '̶', '̷', '̸',
    '̹', '̺', '̻', '̼', '̽', '̾', '̿', '̀', '́', '͂', '̓', '̈́', 'ͅ', '͆', '͇', '͈', '͉', '͊', '͋',
    '͌', '͍', '͎', '͐', '͑', '͒', '͓', '͔', '͕', '͖', '͗', '͘', '͙', '͚', '͛', '͜', '͝', '͞', '͟',
    '͠', '͡', '͢', 'ͣ', 'ͤ', 'ͥ', 'ͦ', 'ͧ', 'ͨ', 'ͩ', 'ͪ', 'ͫ', 'ͬ', 'ͭ', 'ͮ', 'ͯ', '҃', '҄', '҅',
    '҆', '҇', '֑', '֒', '֓', '֔', '֕', '֖', '֗', '֘', '֙', '֚', '֛', '֜', '֝', '֞', '֟', '֠', '֡',
    '֢', '֣', '֤', '֥', '֦', '֧', '֨', '֩', '֪', '֫', '֬', '֭', '֮', '֯', 'ְ', 'ֱ', 'ֲ', 'ֳ', 'ִ',
    'ֵ', 'ֶ', 'ַ', 'ָ', 'ֹ', 'ֺ', 'ֻ', 'ּ', 'ֽ', 'ֿ', 'ׁ', 'ׂ', 'ׄ', 'ׅ', 'ׇ', 'ؐ', 'ؑ', 'ؒ', 'ؓ',
    'ؔ', 'ؕ', 'ؖ', 'ؗ', 'ؘ', 'ؙ', 'ؚ', 'ً', 'ٌ', 'ٍ', 'َ', 'ُ', 'ِ', 'ّ', 'ْ', 'ٓ', 'ٔ', 'ٕ', 'ٖ',
    'ٗ', '٘', 'ٙ', 'ٚ', 'ٛ', 'ٜ', 'ٝ', 'ٞ', 'ٰ', 'ۖ', 'ۗ', 'ۘ', 'ۙ', 'ۚ', 'ۛ', 'ۜ', '۟', '۠', 'ۡ',
    'ۢ', 'ۣ', 'ۤ', 'ۧ', 'ۨ', '۪', '۫', '۬', 'ۭ', 'ܑ', 'ܰ', 'ܱ', 'ܲ', 'ܳ', 'ܴ', 'ܵ', 'ܶ', 'ܷ', 'ܸ',
    'ܹ', 'ܺ', 'ܻ', 'ܼ', 'ܽ', 'ܾ', 'ܿ', '݀', '݁', '݂', '݃', '݄', '݅', '݆', '݇', '݈', '݉', '݊', '߫',
    '߬', '߭', '߮', '߯', '߰', '߱', '߲', '߳', '़', '्', '॑', '॒', '॓', '॔', '়', '্', '਼', '੍', '઼',
    '્', '଼', '୍', '்', '్', 'ౕ', 'ౖ', '಼', '್', '്', '්', 'ุ', 'ู', 'ฺ', '่', '้', '๊', '๋', 'ຸ',
    'ູ', '່', '້', '໊', '໋', '༘', '༙', '༵', '༷', '༹', 'ཱ', 'ི', 'ུ', 'ེ', 'ཻ', 'ོ', 'ཽ', 'ྀ', 'ྂ',
    'ྃ', '྄', '྆', '྇', '࿆', '့', '္', '်', 'ႍ', '፟', '᜔', '᜴', '្', '៝', 'ᢩ', '᤹', '᤺', '᤻', 'ᨗ',
    'ᨘ', '᬴', '᭄', '᭫', '᭬', '᭭', '᭮', '᭯', '᭰', '᭱', '᭲', '᭳', '᮪', '᰷', '᷀', '᷁', '᷂', '᷃', '᷄',
    '᷅', '᷆', '᷇', '᷈', '᷉', '᷊', '᷋', '᷌', '᷍', '᷎', '᷏', '᷐', '᷑', '᷒', 'ᷓ', 'ᷔ', 'ᷕ', 'ᷖ', 'ᷗ',
    'ᷘ', 'ᷙ', 'ᷚ', 'ᷛ', 'ᷜ', 'ᷝ', 'ᷞ', 'ᷟ', 'ᷠ', 'ᷡ', 'ᷢ', 'ᷣ', 'ᷤ', 'ᷥ', 'ᷦ', '᷾', '᷿', '⃐', '⃑',
    '⃒', '⃓', '⃔', '⃕', '⃖', '⃗', '⃘', '⃙', '⃚', '⃛', '⃜', '⃡', '⃥', '⃦', '⃧', '⃨', '⃩', '⃪', '⃫',
    '⃬', '⃭', '⃮', '⃯', '⃰', 'ⷠ', 'ⷡ', 'ⷢ', 'ⷣ', 'ⷤ', 'ⷥ', 'ⷦ', 'ⷧ', 'ⷨ', 'ⷩ', 'ⷪ', 'ⷫ', 'ⷬ', 'ⷭ',
    'ⷮ', 'ⷯ', 'ⷰ', 'ⷱ', 'ⷲ', 'ⷳ', 'ⷴ', 'ⷵ', 'ⷶ', 'ⷷ', 'ⷸ', 'ⷹ', 'ⷺ', 'ⷻ', 'ⷼ', 'ⷽ', 'ⷾ', 'ⷿ', '〪',
    '〫', '〬', '〭', '〮', '〯', '゙', '゚', '꙯', '꙼', '꙽', '꠆', '꣄', '꤫', '꤬', '꤭', '꥓', 'ﬞ', '︠', '︡',
    '︢', '︣', '︤', '︥', '︦',
]
__canonical_class_values: list[int] = [
    230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230,
    230, 230, 232, 220, 220, 220, 220, 232, 216, 220, 220, 220, 220, 220, 202, 202, 220, 220, 220,
    220, 202, 202, 220, 220, 220, 220, 220, 220, 220, 220, 220, 220, 220, 1, 1, 1, 1, 1, 220, 220,
    220, 220, 230, 230, 230, 230, 230, 230, 230, 230, 240, 230, 220, 220, 220, 230, 230, 230, 220,
    220, 230, 230, 230, 220, 220, 220, 220, 230, 232, 220, 220, 230, 233, 234, 234, 233, 234, 234,
    233, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230,
    220, 230, 230, 230, 230, 220, 230, 230, 230, 222, 220, 230, 230, 230, 230, 230, 230, 220, 220,
    220, 220, 220, 220, 230, 230, 220, 230, 230, 222, 228, 230, 10, 11, 12, 13, 14, 15, 16, 17, 18,
    19, 19, 20, 21, 22, 23, 24, 25, 230, 220, 18, 230, 230, 230, 230, 230, 230, 230, 230, 30, 31,
    32, 27, 28, 29, 30, 31, 32, 33, 34, 230, 230, 220, 220, 230, 230, 230, 230, 230, 220, 230, 230,
    35, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 220, 230, 230, 230, 220, 230, 230,
    220, 36, 230, 220, 230, 230, 220, 230, 230, 220, 220, 220, 230, 220, 220, 230, 220, 230, 230,
    230, 220, 230, 220, 230, 220, 230, 220, 230, 230, 230, 230, 230, 230, 230, 230, 230, 220, 230,
    7, 9, 230, 220, 230, 230, 7, 9, 7, 9, 7, 9, 7, 9, 9, 9, 84, 91, 7, 9, 9, 9, 103, 103, 9, 107,
    107, 107, 107, 118, 118, 122, 122, 122, 122, 220, 220, 220, 220, 216, 129, 130, 132, 130, 130,
    130, 130, 130, 230, 230, 9, 230, 230, 220, 7, 9, 9, 220, 230, 9, 9, 9, 230, 228, 222, 230, 220,
    230, 220, 7, 9, 230, 220, 230, 230, 230, 230, 230, 230, 230, 9, 7, 230, 230, 220, 230, 230, 230,
    230, 230, 230, 230, 220, 230, 230, 234, 214, 220, 202, 230, 230, 230, 230, 230, 230, 230, 230,
    230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 220, 230, 230, 1, 1,
    230, 230, 230, 230, 1, 1, 1, 230, 230, 230, 1, 1, 230, 220, 230, 1, 1, 220, 220, 220, 220, 230,
    230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230,
    230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 230, 218, 228, 232, 222, 224, 224,
    8, 8, 230, 230, 230, 9, 9, 220, 220, 220, 9, 26, 230, 230, 230, 230, 230, 230, 230,
]
__max_byte: int = 0xFF
__bidi_character_type_item_index: int = 0
__unicode_general_category_item_index: int = 1
__unicode_canonical_class_item_index: int = 2
__unicode_decomposition_type_item_index: int = 3
__char_data: IntBigArray = IntBigArray(65536)
__decompose_map: dict[str, str]
__compose_map_1: IntToCharDictionary
__compose_map_2: StringToCharDictionary


@overload
def compose(firstChar: str, secondChar: str, /) -> str: ...
@overload
def compose(sequence: str, /) -> str: ...
def compose(firstChar: str, secondChar: str = ..., /) -> str:
    if secondChar is ...:
        sequence = firstChar
        if need_use_first_compose_map(sequence):
            value = __compose_map_1[get_int_32_key(sequence)]
            return NotAChar if IntToCharDictionary.is_null_substitute(value) else value
        value = __compose_map_2[sequence]
        return NotAChar if StringToCharDictionary.is_null_substitute(value) else value
    value = __compose_map_1[
        ((((ord(firstChar) << 16) | ord(secondChar)) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
    ]
    return NotAChar if IntToCharDictionary.is_null_substitute(value) else value


def get_bidi_character_type(c: str) -> BidiCharacterType:
    return BidiCharacterType(get_char_data_item(c, __bidi_character_type_item_index))


def get_char_data_item(c: str, itemIndex: int) -> int:
    code = ord(c)
    if code > 0xFFFF:
        code = 0xD800 + ((code - 0x10000) >> 10)
    stored_value = __char_data[code]
    if itemIndex == 0:
        return stored_value & __max_byte
    offset = itemIndex * 8
    return (stored_value & (__max_byte << offset)) >> offset


@overload
def get_int_32_key(key: str, /) -> int: ...
@overload
def get_int_32_key(firstChar: str, secondChar: str, /) -> int: ...
def get_int_32_key(key: str, secondChar: str = ..., /) -> int:
    if secondChar is ...:
        if len(key) == 1:
            return ((((ord(NotAChar) << 16) | ord(key[0])) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        if len(key) == 2:
            first_char = key[0]
            return ((((ord(first_char) << 16) | ord(key[1])) + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        raise ArgumentOutOfRangeException("key")
    return ((((ord(key) << 16) | ord(secondChar)) + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def get_unicode_canonical_class(c: str) -> UnicodeCanonicalClass:
    return UnicodeCanonicalClass(get_char_data_item(c, __unicode_canonical_class_item_index))


def get_unicode_decomposition_type(c: str) -> UnicodeDecompositionType:
    return UnicodeDecompositionType(get_char_data_item(c, __unicode_decomposition_type_item_index))


def get_unicode_general_category(c: str) -> UnicodeGeneralCategory:
    return UnicodeGeneralCategory(get_char_data_item(c, __unicode_general_category_item_index))


def init_bidi_character_types() -> None:
    bct_list_lre = [0x202A, 1]
    bct_list_lro = [0x202D, 1]
    bct_list_r = [
    1470, 1, 1472, 1, 1475, 1, 1478, 1, 1488, 27, 1520, 5, 1984, 43, 2036, 2, 2042, 1, 8207, 1,
    64285, 1, 64287, 10, 64298, 13, 64312, 5, 64318, 1, 64320, 2, 64323, 2, 64326, 10,
]
    bct_list_al = [
    1544, 1, 1547, 1, 1549, 1, 1563, 1, 1566, 2, 1568, 43, 1645, 3, 1649, 101, 1765, 2, 1774, 2,
    1786, 20, 1808, 1, 1810, 30, 1869, 89, 1969, 1, 64336, 98, 64467, 363, 64848, 64, 64914, 54,
    65008, 13, 65136, 5, 65142, 135,
]
    bct_list_rle = [0x202B, 1]
    bct_list_rlo = [0x202E, 1]
    bct_list_pdf = [0x202C, 1]
    bct_list_en = [0x0030, 10, 0x00B2, 2, 0x00B9, 1, 0x06F0, 10, 0x2070, 1, 0x2074,
                   6, 0x2080, 10, 0x2488, 20, 0xFF10, 10]
    bct_list_es = [0x002B, 1, 0x002D, 1, 0x207A, 2, 0x208A, 2, 0x2212, 1, 0xFB29,
                   1, 0xFE62, 2, 0xFF0B, 1, 0xFF0D, 1]
    bct_list_et = [
    35, 3, 162, 4, 176, 2, 1545, 2, 1642, 1, 2546, 2, 2801, 1, 3065, 1, 3647, 1, 6107, 1, 8240, 5,
    8352, 22, 8494, 1, 8723, 1, 65119, 1, 65129, 2, 65283, 3, 65504, 2, 65509, 2,
]
    bct_list_an = [0x0600, 4, 0x0660, 10, 0x066B, 2, 0x06DD, 1]
    bct_list_cs = [
    44, 1, 46, 2, 58, 1, 160, 1, 1548, 1, 8239, 1, 8260, 1, 65104, 1, 65106, 1, 65109, 1, 65292, 1,
    65294, 2, 65306, 1,
]
    bct_list_nsm = [
    768, 112, 1155, 7, 1425, 45, 1471, 1, 1473, 2, 1476, 2, 1479, 1, 1552, 11, 1611, 20, 1648, 1,
    1750, 7, 1758, 7, 1767, 2, 1770, 4, 1809, 1, 1840, 27, 1958, 11, 2027, 9, 2305, 2, 2364, 1,
    2369, 8, 2381, 1, 2385, 4, 2402, 2, 2433, 1, 2492, 1, 2497, 4, 2509, 1, 2530, 2, 2561, 2, 2620,
    1, 2625, 2, 2631, 2, 2635, 3, 2641, 1, 2672, 2, 2677, 1, 2689, 2, 2748, 1, 2753, 5, 2759, 2,
    2765, 1, 2786, 2, 2817, 1, 2876, 1, 2879, 1, 2881, 4, 2893, 1, 2902, 1, 2914, 2, 2946, 1, 3008,
    1, 3021, 1, 3134, 3, 3142, 3, 3146, 4, 3157, 2, 3170, 2, 3260, 1, 3276, 2, 3298, 2, 3393, 4,
    3405, 1, 3426, 2, 3530, 1, 3538, 3, 3542, 1, 3633, 1, 3636, 7, 3655, 8, 3761, 1, 3764, 6, 3771,
    2, 3784, 6, 3864, 2, 3893, 1, 3895, 1, 3897, 1, 3953, 14, 3968, 5, 3974, 2, 3984, 8, 3993, 36,
    4038, 1, 4141, 4, 4146, 6, 4153, 2, 4157, 2, 4184, 2, 4190, 3, 4209, 4, 4226, 1, 4229, 2, 4237,
    1, 4959, 1, 5906, 3, 5938, 3, 5970, 2, 6002, 2, 6071, 7, 6086, 1, 6089, 11, 6109, 1, 6155, 3,
    6313, 1, 6432, 3, 6439, 2, 6450, 1, 6457, 3, 6679, 2, 6912, 4, 6964, 1, 6966, 5, 6972, 1, 6978,
    1, 7019, 9, 7040, 2, 7074, 4, 7080, 2, 7212, 8, 7222, 2, 7616, 39, 7678, 2, 8400, 33, 11744, 32,
    12330, 6, 12441, 2, 42607, 4, 42620, 2, 43010, 1, 43014, 1, 43019, 1, 43045, 2, 43204, 1, 43302,
    8, 43335, 11, 43561, 6, 43569, 2, 43573, 2, 43587, 1, 43596, 1, 64286, 1, 65024, 16, 65056, 7,
]
    bct_list_bn = [0, 9, 14, 14, 127, 6, 134, 26, 173, 1, 1807, 1, 8203, 3, 8288, 5, 8298, 6, 65279, 1, 65534, 2]
    bct_list_b = [0x000A, 1, 0x000D, 1, 0x001C, 3, 0x0085, 1, 0x2029, 1]
    bct_list_s = [0x0009, 1, 0x000B, 1, 0x001F, 1]
    bct_list_ws = [0x000C, 1, 0x0020, 1, 0x1680, 1, 0x180E, 1, 0x2000, 11, 0x2028,
                   1, 0x205F, 1, 0x3000, 1]
    bct_list_on = [
    33, 2, 38, 5, 59, 6, 91, 6, 123, 4, 161, 1, 166, 4, 171, 2, 174, 2, 180, 1, 182, 3, 187, 5, 215,
    1, 247, 1, 697, 2, 706, 14, 722, 14, 741, 9, 751, 17, 884, 2, 894, 1, 900, 2, 903, 1, 1014, 1,
    1418, 1, 1542, 2, 1550, 2, 1769, 1, 2038, 4, 3059, 6, 3066, 1, 3192, 7, 3313, 2, 3898, 4, 5008,
    10, 5787, 2, 6128, 10, 6144, 11, 6464, 1, 6468, 2, 6622, 34, 8125, 1, 8127, 3, 8141, 3, 8157, 3,
    8173, 3, 8189, 2, 8208, 24, 8245, 15, 8261, 26, 8316, 3, 8332, 3, 8448, 2, 8451, 4, 8456, 2,
    8468, 1, 8470, 3, 8478, 6, 8485, 1, 8487, 1, 8489, 1, 8506, 2, 8512, 5, 8522, 4, 8531, 13, 8592,
    130, 8724, 290, 9083, 26, 9110, 82, 9216, 39, 9280, 11, 9312, 40, 9450, 436, 9888, 12, 9901, 16,
    9920, 4, 9985, 4, 9990, 4, 9996, 28, 10025, 35, 10061, 1, 10063, 4, 10070, 1, 10072, 7, 10081,
    52, 10136, 24, 10161, 14, 10176, 11, 10188, 1, 10192, 48, 10496, 589, 11088, 5, 11493, 6, 11513,
    7, 11776, 49, 11904, 26, 11931, 89, 12032, 214, 12272, 12, 12289, 4, 12296, 25, 12336, 1, 12342,
    2, 12349, 3, 12443, 2, 12448, 1, 12539, 1, 12736, 36, 12829, 2, 12880, 16, 12924, 3, 12977, 15,
    13004, 4, 13175, 4, 13278, 2, 13311, 1, 19904, 64, 42128, 55, 42509, 3, 42611, 1, 42622, 2,
    42752, 34, 42888, 1, 43048, 4, 43124, 4, 64830, 2, 65021, 1, 65040, 10, 65072, 32, 65105, 1,
    65108, 1, 65110, 9, 65120, 2, 65124, 3, 65128, 1, 65131, 1, 65281, 2, 65286, 5, 65307, 6, 65339,
    6, 65371, 11, 65506, 3, 65512, 7, 65529, 5,
]

    pairs = (
        (bct_list_lre, BidiCharacterType.LRE),
        (bct_list_lro, BidiCharacterType.LRO),
        (bct_list_r, BidiCharacterType.R),
        (bct_list_al, BidiCharacterType.AL),
        (bct_list_rle, BidiCharacterType.RLE),
        (bct_list_rlo, BidiCharacterType.RLO),
        (bct_list_pdf, BidiCharacterType.PDF),
        (bct_list_en, BidiCharacterType.EN),
        (bct_list_es, BidiCharacterType.ES),
        (bct_list_et, BidiCharacterType.ET),
        (bct_list_an, BidiCharacterType.AN),
        (bct_list_cs, BidiCharacterType.CS),
        (bct_list_nsm, BidiCharacterType.NSM),
        (bct_list_bn, BidiCharacterType.BN),
        (bct_list_b, BidiCharacterType.B),
        (bct_list_s, BidiCharacterType.S),
        (bct_list_ws, BidiCharacterType.WS),
        (bct_list_on, BidiCharacterType.ON),
    )
    for ranges, kind in pairs:
        for i in range(0, len(ranges), 2):
            for j in range(ranges[i], ranges[i] + ranges[i + 1]):
                set_char_data_item(chr(j), __bidi_character_type_item_index, int(kind))


def init_unicode_decomposition_types() -> None:
    udt_list_font = [
    8450, 1, 8458, 10, 8469, 1, 8473, 5, 8484, 1, 8488, 1, 8492, 2, 8495, 3, 8499, 2, 8505, 1, 8508,
    5, 8517, 5, 64288, 10,
]
    udt_list_no_break = [0x00A0, 1, 0x0F0C, 1, 0x2007, 1, 0x2011, 1, 0x202F, 1]
    udt_list_initial = [
    64340, 1, 64344, 1, 64348, 1, 64352, 1, 64356, 1, 64360, 1, 64364, 1, 64368, 1, 64372, 1, 64376,
    1, 64380, 1, 64384, 1, 64400, 1, 64404, 1, 64408, 1, 64412, 1, 64418, 1, 64424, 1, 64428, 1,
    64469, 1, 64486, 1, 64488, 1, 64504, 1, 64507, 1, 64510, 1, 64663, 72, 64813, 7, 64848, 1,
    64850, 6, 64857, 1, 64860, 2, 64864, 2, 64867, 1, 64869, 1, 64872, 1, 64875, 1, 64877, 1, 64880,
    1, 64882, 2, 64887, 1, 64893, 1, 64899, 1, 64902, 1, 64904, 3, 64908, 4, 64914, 4, 64920, 1,
    64925, 1, 64948, 2, 64952, 1, 64954, 1, 64963, 3, 65163, 1, 65169, 1, 65175, 1, 65179, 1, 65183,
    1, 65187, 1, 65191, 1, 65203, 1, 65207, 1, 65211, 1, 65215, 1, 65219, 1, 65223, 1, 65227, 1,
    65231, 1, 65235, 1, 65239, 1, 65243, 1, 65247, 1, 65251, 1, 65255, 1, 65259, 1, 65267, 1,
]
    udt_list_medial = [
    64341, 1, 64345, 1, 64349, 1, 64353, 1, 64357, 1, 64361, 1, 64365, 1, 64369, 1, 64373, 1, 64377,
    1, 64381, 1, 64385, 1, 64401, 1, 64405, 1, 64409, 1, 64413, 1, 64419, 1, 64425, 1, 64429, 1,
    64470, 1, 64487, 1, 64489, 1, 64511, 1, 64735, 22, 64820, 8, 65137, 1, 65143, 1, 65145, 1,
    65147, 1, 65149, 1, 65151, 1, 65164, 1, 65170, 1, 65176, 1, 65180, 1, 65184, 1, 65188, 1, 65192,
    1, 65204, 1, 65208, 1, 65212, 1, 65216, 1, 65220, 1, 65224, 1, 65228, 1, 65232, 1, 65236, 1,
    65240, 1, 65244, 1, 65248, 1, 65252, 1, 65256, 1, 65260, 1, 65268, 1,
]
    udt_list_final = [
    64337, 1, 64339, 1, 64343, 1, 64347, 1, 64351, 1, 64355, 1, 64359, 1, 64363, 1, 64367, 1, 64371,
    1, 64375, 1, 64379, 1, 64383, 1, 64387, 1, 64389, 1, 64391, 1, 64393, 1, 64395, 1, 64397, 1,
    64399, 1, 64403, 1, 64407, 1, 64411, 1, 64415, 1, 64417, 1, 64421, 1, 64423, 1, 64427, 1, 64431,
    1, 64433, 1, 64468, 1, 64472, 1, 64474, 1, 64476, 1, 64479, 1, 64481, 1, 64483, 1, 64485, 1,
    64491, 1, 64493, 1, 64495, 1, 64497, 1, 64499, 1, 64501, 1, 64503, 1, 64506, 1, 64509, 1, 64612,
    51, 64785, 28, 64828, 1, 64849, 1, 64856, 1, 64858, 2, 64862, 2, 64866, 1, 64868, 1, 64870, 2,
    64873, 2, 64876, 1, 64878, 2, 64881, 1, 64884, 3, 64888, 5, 64894, 5, 64900, 2, 64903, 1, 64907,
    1, 64918, 2, 64921, 4, 64926, 22, 64950, 2, 64953, 1, 64955, 8, 64966, 2, 65154, 1, 65156, 1,
    65158, 1, 65160, 1, 65162, 1, 65166, 1, 65168, 1, 65172, 1, 65174, 1, 65178, 1, 65182, 1, 65186,
    1, 65190, 1, 65194, 1, 65196, 1, 65198, 1, 65200, 1, 65202, 1, 65206, 1, 65210, 1, 65214, 1,
    65218, 1, 65222, 1, 65226, 1, 65230, 1, 65234, 1, 65238, 1, 65242, 1, 65246, 1, 65250, 1, 65254,
    1, 65258, 1, 65262, 1, 65264, 1, 65266, 1, 65270, 1, 65272, 1, 65274, 1, 65276, 1,
]
    udt_list_isolated = [
    64336, 1, 64338, 1, 64342, 1, 64346, 1, 64350, 1, 64354, 1, 64358, 1, 64362, 1, 64366, 1, 64370,
    1, 64374, 1, 64378, 1, 64382, 1, 64386, 1, 64388, 1, 64390, 1, 64392, 1, 64394, 1, 64396, 1,
    64398, 1, 64402, 1, 64406, 1, 64410, 1, 64414, 1, 64416, 1, 64420, 1, 64422, 1, 64426, 1, 64430,
    1, 64432, 1, 64467, 1, 64471, 1, 64473, 1, 64475, 1, 64477, 2, 64480, 1, 64482, 1, 64484, 1,
    64490, 1, 64492, 1, 64494, 1, 64496, 1, 64498, 1, 64500, 1, 64502, 1, 64505, 1, 64508, 1, 64512,
    100, 64757, 28, 64829, 1, 65008, 13, 65136, 1, 65138, 1, 65140, 1, 65142, 1, 65144, 1, 65146, 1,
    65148, 1, 65150, 1, 65152, 2, 65155, 1, 65157, 1, 65159, 1, 65161, 1, 65165, 1, 65167, 1, 65171,
    1, 65173, 1, 65177, 1, 65181, 1, 65185, 1, 65189, 1, 65193, 1, 65195, 1, 65197, 1, 65199, 1,
    65201, 1, 65205, 1, 65209, 1, 65213, 1, 65217, 1, 65221, 1, 65225, 1, 65229, 1, 65233, 1, 65237,
    1, 65241, 1, 65245, 1, 65249, 1, 65253, 1, 65257, 1, 65261, 1, 65263, 1, 65265, 1, 65269, 1,
    65271, 1, 65273, 1, 65275, 1,
]
    udt_list_circle = [0x2460, 20, 0x24B6, 53, 0x3251, 46, 0x3280, 64, 0x32D0, 47]
    udt_list_super = [
    170, 1, 178, 2, 185, 2, 688, 9, 736, 5, 4348, 1, 7468, 3, 7472, 11, 7484, 18, 7503, 19, 7544, 1,
    7579, 37, 8304, 2, 8308, 12, 8480, 1, 8482, 1, 11389, 1, 11631, 1, 12690, 14, 42864, 1,
]
    udt_list_sub = [0x1D62, 9, 0x2080, 15, 0x2090, 5, 0x2C7C, 1]
    udt_list_vertical = [0x309F, 1, 0x30FF, 1, 0xFE10, 10, 0xFE30, 21, 0xFE47, 2]
    udt_list_wide = [0x3000, 1, 0xFF01, 96, 0xFFE0, 7]
    udt_list_narrow = [0xFF61, 94, 0xFFC2, 6, 0xFFCA, 6, 0xFFD2, 6, 0xFFDA, 3, 0xFFE8, 7]
    udt_list_small = [0xFE50, 3, 0xFE54, 19, 0xFE68, 4]
    udt_list_square = [0x3250, 1, 0x32CC, 4, 0x3300, 88, 0x3371, 111, 0x33FF, 1]
    udt_list_fraction = [0x00BC, 3, 0x2153, 13]
    udt_list_compat = [
    168, 1, 175, 1, 180, 2, 184, 1, 306, 2, 319, 2, 329, 1, 383, 1, 452, 9, 497, 3, 728, 6, 890, 1,
    900, 1, 976, 3, 981, 2, 1008, 3, 1012, 2, 1017, 1, 1415, 1, 1653, 4, 3635, 1, 3763, 1, 3804, 2,
    3959, 1, 3961, 1, 7834, 1, 8125, 1, 8127, 2, 8190, 1, 8194, 5, 8200, 3, 8215, 1, 8228, 3, 8243,
    2, 8246, 2, 8252, 1, 8254, 1, 8263, 3, 8279, 1, 8287, 1, 8360, 1, 8448, 2, 8451, 1, 8453, 3,
    8457, 1, 8470, 1, 8481, 1, 8501, 4, 8507, 1, 8544, 32, 8748, 2, 8751, 2, 9332, 66, 10764, 1,
    10868, 3, 11935, 1, 12019, 1, 12032, 214, 12342, 1, 12344, 3, 12443, 2, 12593, 94, 12800, 31,
    12832, 36, 12992, 12, 13144, 25, 13280, 31, 64256, 7, 64275, 5, 64335, 1, 65097, 7,
]

    pairs = (
        (udt_list_font, UnicodeDecompositionType.Font),
        (udt_list_no_break, UnicodeDecompositionType.NoBreak),
        (udt_list_initial, UnicodeDecompositionType.Initial),
        (udt_list_medial, UnicodeDecompositionType.Medial),
        (udt_list_final, UnicodeDecompositionType.Final),
        (udt_list_isolated, UnicodeDecompositionType.Isolated),
        (udt_list_circle, UnicodeDecompositionType.Circle),
        (udt_list_super, UnicodeDecompositionType.Super),
        (udt_list_sub, UnicodeDecompositionType.Sub),
        (udt_list_vertical, UnicodeDecompositionType.Vertical),
        (udt_list_wide, UnicodeDecompositionType.Wide),
        (udt_list_narrow, UnicodeDecompositionType.Narrow),
        (udt_list_small, UnicodeDecompositionType.Small),
        (udt_list_square, UnicodeDecompositionType.Square),
        (udt_list_fraction, UnicodeDecompositionType.Fraction),
        (udt_list_compat, UnicodeDecompositionType.Compat),
    )
    for ranges, kind in pairs:
        for i in range(0, len(ranges), 2):
            for j in range(ranges[i], ranges[i] + ranges[i + 1]):
                set_char_data_item(chr(j), __unicode_decomposition_type_item_index, int(kind))


def is_number_separator_type(type: BidiCharacterType) -> bool:
    return (type == BidiCharacterType.ES) or (type == BidiCharacterType.CS)


def is_strong_bidi_character_type(c: str) -> bool:
    bidi_character_type = get_bidi_character_type(c)
    return (bidi_character_type == BidiCharacterType.L) or \
        (bidi_character_type == BidiCharacterType.R) or \
        (bidi_character_type == BidiCharacterType.AL)


def is_strong_ltr_bidi_character_type(c: str) -> bool:
    return get_bidi_character_type(c) == BidiCharacterType.L


def is_strong_rtl_bidi_character_type(c: str) -> bool:
    bidi_character_type = get_bidi_character_type(c)
    return (bidi_character_type == BidiCharacterType.R) or \
        (bidi_character_type == BidiCharacterType.AL)


def need_use_first_compose_map(key: str) -> bool:
    return len(key) <= 2


def set_char_data_item(c: str, itemIndex: int, value: int) -> None:
    stored_value = __char_data[ord(c)]
    if itemIndex == 0:
        stored_value = (stored_value & ~__max_byte) | (value & __max_byte)
    else:
        offset = itemIndex * 8
        byte_mask = __max_byte << offset
        stored_value = (stored_value & ~byte_mask) | ((value << offset) & byte_mask)
    __char_data[ord(c)] = stored_value


def set_default_char_data() -> None:

    set_char_data_item('\x00', __bidi_character_type_item_index, int(BidiCharacterType.L))
    set_char_data_item('\x00', __unicode_general_category_item_index, int(UnicodeGeneralCategory.Cn))
    set_char_data_item('\x00', __unicode_decomposition_type_item_index, int(UnicodeDecompositionType.None_))
    set_char_data_item('\x00', __unicode_canonical_class_item_index, int(UnicodeCanonicalClass.NR))

    default_char_data = __char_data[ord('\x00')]
    for i in range(1, 0xFFFF + 1):
        __char_data[i] = default_char_data


def _static_init() -> None:
    global __decompose_map, __compose_map_1, __compose_map_2
    set_default_char_data()
    init_bidi_character_types()
    init_unicode_general_categories()
    init_unicode_decomposition_types()
    init_unicode_canonical_classes()

    __decompose_map = get_decompose_map()
    compose_map_initializer = UnicodeCharacterComposeMap()
    __compose_map_1 = compose_map_initializer.get_map_1()
    __compose_map_2 = compose_map_initializer.get_map_2()


_static_init()