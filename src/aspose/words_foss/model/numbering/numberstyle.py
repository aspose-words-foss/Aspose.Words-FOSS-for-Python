# generated from process group numberstyle
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class NumberStyle(IntEnum):

    ARABIC = 0
    Arabic = ARABIC
    UPPERCASE_ROMAN = 1
    UppercaseRoman = UPPERCASE_ROMAN
    LOWERCASE_ROMAN = 2
    LowercaseRoman = LOWERCASE_ROMAN
    UPPERCASE_LETTER = 3
    UppercaseLetter = UPPERCASE_LETTER
    LOWERCASE_LETTER = 4
    LowercaseLetter = LOWERCASE_LETTER
    ORDINAL = 5
    Ordinal = ORDINAL
    NUMBER = 6
    Number = NUMBER
    ORDINAL_TEXT = 7
    OrdinalText = ORDINAL_TEXT
    HEX = 8
    Hex = HEX
    CHICAGO_MANUAL = 9
    ChicagoManual = CHICAGO_MANUAL
    KANJI = 10
    Kanji = KANJI
    KANJI_DIGIT = 11
    KanjiDigit = KANJI_DIGIT
    AIUEO_HALF_WIDTH = 12
    AiueoHalfWidth = AIUEO_HALF_WIDTH
    IROHA_HALF_WIDTH = 13
    IrohaHalfWidth = IROHA_HALF_WIDTH
    ARABIC_FULL_WIDTH = 14
    ArabicFullWidth = ARABIC_FULL_WIDTH
    ARABIC_HALF_WIDTH = 15
    ArabicHalfWidth = ARABIC_HALF_WIDTH
    KANJI_TRADITIONAL = 16
    KanjiTraditional = KANJI_TRADITIONAL
    KANJI_TRADITIONAL2 = 17
    KanjiTraditional2 = KANJI_TRADITIONAL2
    NUMBER_IN_CIRCLE = 18
    NumberInCircle = NUMBER_IN_CIRCLE
    DECIMAL_FULL_WIDTH = 19
    DecimalFullWidth = DECIMAL_FULL_WIDTH
    AIUEO = 20
    Aiueo = AIUEO
    IROHA = 21
    Iroha = IROHA
    LEADING_ZERO = 22
    LeadingZero = LEADING_ZERO
    BULLET = 23
    Bullet = BULLET
    GANADA = 24
    Ganada = GANADA
    CHOSUNG = 25
    Chosung = CHOSUNG
    GB1 = 26
    GB2 = 27
    GB3 = 28
    GB4 = 29
    ZODIAC1 = 30
    Zodiac1 = ZODIAC1
    ZODIAC2 = 31
    Zodiac2 = ZODIAC2
    ZODIAC3 = 32
    Zodiac3 = ZODIAC3
    TRAD_CHIN_NUM1 = 33
    TradChinNum1 = TRAD_CHIN_NUM1
    TRAD_CHIN_NUM2 = 34
    TradChinNum2 = TRAD_CHIN_NUM2
    TRAD_CHIN_NUM3 = 35
    TradChinNum3 = TRAD_CHIN_NUM3
    TRAD_CHIN_NUM4 = 36
    TradChinNum4 = TRAD_CHIN_NUM4
    SIMP_CHIN_NUM1 = 37
    SimpChinNum1 = SIMP_CHIN_NUM1
    SIMP_CHIN_NUM2 = 38
    SimpChinNum2 = SIMP_CHIN_NUM2
    SIMP_CHIN_NUM3 = 39
    SimpChinNum3 = SIMP_CHIN_NUM3
    SIMP_CHIN_NUM4 = 40
    SimpChinNum4 = SIMP_CHIN_NUM4
    HANJA_READ = 41
    HanjaRead = HANJA_READ
    HANJA_READ_DIGIT = 42
    HanjaReadDigit = HANJA_READ_DIGIT
    HANGUL = 43
    Hangul = HANGUL
    HANJA = 44
    Hanja = HANJA
    HEBREW1 = 45
    Hebrew1 = HEBREW1
    ARABIC1 = 46
    Arabic1 = ARABIC1
    HEBREW2 = 47
    Hebrew2 = HEBREW2
    ARABIC2 = 48
    Arabic2 = ARABIC2
    HINDI_LETTER1 = 49
    HindiLetter1 = HINDI_LETTER1
    HINDI_LETTER2 = 50
    HindiLetter2 = HINDI_LETTER2
    HINDI_ARABIC = 51
    HindiArabic = HINDI_ARABIC
    HINDI_CARDINAL_TEXT = 52
    HindiCardinalText = HINDI_CARDINAL_TEXT
    THAI_LETTER = 53
    ThaiLetter = THAI_LETTER
    THAI_ARABIC = 54
    ThaiArabic = THAI_ARABIC
    THAI_CARDINAL_TEXT = 55
    ThaiCardinalText = THAI_CARDINAL_TEXT
    VIET_CARDINAL_TEXT = 56
    VietCardinalText = VIET_CARDINAL_TEXT
    NUMBER_IN_DASH = 57
    NumberInDash = NUMBER_IN_DASH
    LOWERCASE_RUSSIAN = 58
    LowercaseRussian = LOWERCASE_RUSSIAN
    UPPERCASE_RUSSIAN = 59
    UppercaseRussian = UPPERCASE_RUSSIAN
    NONE = 255
    None_ = NONE
    CUSTOM = 65280
    Custom = CUSTOM

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


NumberStyle.name = _api.names({'AIUEO': 'Aiueo', 'AIUEO_HALF_WIDTH': 'AiueoHalfWidth', 'ARABIC': 'Arabic', 'ARABIC1': 'Arabic1', 'ARABIC2': 'Arabic2', 'ARABIC_FULL_WIDTH': 'ArabicFullWidth', 'ARABIC_HALF_WIDTH': 'ArabicHalfWidth', 'BULLET': 'Bullet', 'CHICAGO_MANUAL': 'ChicagoManual', 'CHOSUNG': 'Chosung', 'CUSTOM': 'Custom', 'DECIMAL_FULL_WIDTH': 'DecimalFullWidth', 'GANADA': 'Ganada', 'HANGUL': 'Hangul', 'HANJA': 'Hanja', 'HANJA_READ': 'HanjaRead', 'HANJA_READ_DIGIT': 'HanjaReadDigit', 'HEBREW1': 'Hebrew1', 'HEBREW2': 'Hebrew2', 'HEX': 'Hex', 'HINDI_ARABIC': 'HindiArabic', 'HINDI_CARDINAL_TEXT': 'HindiCardinalText', 'HINDI_LETTER1': 'HindiLetter1', 'HINDI_LETTER2': 'HindiLetter2', 'IROHA': 'Iroha', 'IROHA_HALF_WIDTH': 'IrohaHalfWidth', 'KANJI': 'Kanji', 'KANJI_DIGIT': 'KanjiDigit', 'KANJI_TRADITIONAL': 'KanjiTraditional', 'KANJI_TRADITIONAL2': 'KanjiTraditional2', 'LEADING_ZERO': 'LeadingZero', 'LOWERCASE_LETTER': 'LowercaseLetter', 'LOWERCASE_ROMAN': 'LowercaseRoman', 'LOWERCASE_RUSSIAN': 'LowercaseRussian', 'NONE': 'None_', 'NUMBER': 'Number', 'NUMBER_IN_CIRCLE': 'NumberInCircle', 'NUMBER_IN_DASH': 'NumberInDash', 'ORDINAL': 'Ordinal', 'ORDINAL_TEXT': 'OrdinalText', 'SIMP_CHIN_NUM1': 'SimpChinNum1', 'SIMP_CHIN_NUM2': 'SimpChinNum2', 'SIMP_CHIN_NUM3': 'SimpChinNum3', 'SIMP_CHIN_NUM4': 'SimpChinNum4', 'THAI_ARABIC': 'ThaiArabic', 'THAI_CARDINAL_TEXT': 'ThaiCardinalText', 'THAI_LETTER': 'ThaiLetter', 'TRAD_CHIN_NUM1': 'TradChinNum1', 'TRAD_CHIN_NUM2': 'TradChinNum2', 'TRAD_CHIN_NUM3': 'TradChinNum3', 'TRAD_CHIN_NUM4': 'TradChinNum4', 'UPPERCASE_LETTER': 'UppercaseLetter', 'UPPERCASE_ROMAN': 'UppercaseRoman', 'UPPERCASE_RUSSIAN': 'UppercaseRussian', 'VIET_CARDINAL_TEXT': 'VietCardinalText', 'ZODIAC1': 'Zodiac1', 'ZODIAC2': 'Zodiac2', 'ZODIAC3': 'Zodiac3'})
