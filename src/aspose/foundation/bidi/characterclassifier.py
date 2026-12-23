from __future__ import annotations

from typing import overload

from aspose.foundation.bidi import unicodecharacterdataresolver
from aspose.foundation.bidi import unicodegeneralcategory
from aspose.foundation.bidi import unicodeutil


def is_arabic(ch: int) -> bool:
    return unicodeutil.is_arabic_character(ch)


def is_arabic_numeral_separator(ch: str) -> bool:
    return ch in ('\u060C', '\u066B', '\u066C')


def is_bengali(ch: str) -> bool:
    return 0x0980 <= ord(ch) <= 0x09FF


def is_chinese_japanese(c: str) -> bool:
    code = ord(c)
    return ((0x4E00 <= code <= 0x9FFF) or  # isChinese
            (0x3040 <= code <= 0x30FF) or  # isJapaneseKana
            (0xFF01 <= code <= 0xFF5E) or  # isFullWidthChar
            (0x3000 <= code <= 0x303F))    # isIdeographicPunctuation


@overload
def is_cjk(ch: int, /) -> bool: ...
@overload
def is_cjk(ch: str, /) -> bool: ...
def is_cjk(ch: int | str, /) -> bool:
    code = ord(ch) if isinstance(ch, str) else ch
    # Unicode blocks from [CJK Radicals] to [Yi Radicals]
    if 0x2E80 <= code <= 0xA4CF:
        return True
    # Unicode block [Hangul Jamo Extended-A]
    if 0xA960 <= code <= 0xA97F:
        return True
    # Unicode blocks [Hangul Syllables] and [Hangul Jamo Extended-B]
    if 0xAC00 <= code <= 0xD7FF:
        return True
    # Unicode block [CJK Compatibility Ideographs]
    if 0xF900 <= code <= 0xFAFF:
        return True
    # Unicode block [CJK Compatibility Forms]
    if 0xFE30 <= code <= 0xFE4F:
        return True
    # Unicode block [Halfwidth and Fullwidth Forms]
    if 0xFF00 <= code <= 0xFFEF:
        return True
    return False


def is_common_numeral_separator(ch: str) -> bool:
    return ch in ('.', ',', ':')


def is_decimal_digit(ch: str) -> bool:
    # char.IsDigit: a decimal digit, the Unicode category Nd
    return ch.isdecimal()


def is_devanagari(ch: str) -> bool:
    code = ord(ch)
    return ((0x0900 <= code <= 0x097F) or  # Devanagari
            (0xA8E0 <= code <= 0xA8FF) or  # Devanagari Extended
            (0x1CD0 <= code <= 0x1CFF))    # Vedic Extensions


def is_european_numeral(ch: str) -> bool:
    return '0' <= ch <= '9'


def is_hebrew(ch: str) -> bool:
    code = ord(ch)
    return (0x0590 <= code <= 0x05FF) or (0xFB1D <= code <= 0xFB4F)


def is_hebrew_numeral_separator(ch: str) -> bool:
    return ch in ('+', '-', '/', '%')


def is_korean(c: str) -> bool:
    code = ord(c)
    return ((0xA960 <= code <= 0xA97F) or  # Hangul Jamo Extended-A
            (0xAC00 <= code <= 0xD7AF))    # Hangul Syllables and Jamo Extended-B


def is_letter(ch: str) -> bool:
    category = unicodecharacterdataresolver.get_unicode_general_category(ch)
    return (category == unicodegeneralcategory.UnicodeGeneralCategory.Lu
            or category == unicodegeneralcategory.UnicodeGeneralCategory.Ll)


def is_mathematical_operators(ch: str) -> bool:
    return 0x2200 <= ord(ch) <= 0x22FF


def is_numeral_separator(ch: str, isHebrewLocale: bool) -> bool:
    return (is_common_numeral_separator(ch)
            or is_arabic_numeral_separator(ch)
            or (isHebrewLocale and is_hebrew_numeral_separator(ch)))


def is_punctuation(ch: str) -> bool:
    category = unicodecharacterdataresolver.get_unicode_general_category(ch)
    return category in (
        unicodegeneralcategory.UnicodeGeneralCategory.Ps,
        unicodegeneralcategory.UnicodeGeneralCategory.Pe,
        unicodegeneralcategory.UnicodeGeneralCategory.Pi,
        unicodegeneralcategory.UnicodeGeneralCategory.Pf,
        unicodegeneralcategory.UnicodeGeneralCategory.Po,
    )


def is_rtl_script(ch: str) -> bool:
    return is_hebrew(ch) or is_arabic(ord(ch))


def is_surrogate_cjk(code: int) -> bool:
    return ((0x20000 <= code <= 0x2A6DF) or  # CJK Unified Ideographs Extension B
            (0x2A700 <= code <= 0x2B73F) or  # CJK Unified Ideographs Extension C
            (0x2B740 <= code <= 0x2B81F) or  # CJK Unified Ideographs Extension D
            (0x2B820 <= code <= 0x2CEAF) or  # CJK Unified Ideographs Extension E
            (0x2F800 <= code <= 0x2FA1F))    # CJK Compatibility Ideographs Supplement


def is_thai(ch: str) -> bool:
    return 0x0E00 <= ord(ch) <= 0x0E7F