# generated from process group generalformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class GeneralFormat(IntEnum):

    NONE = 0
    None_ = NONE
    AIUEO = 1
    Aiueo = AIUEO
    UPPERCASE_ALPHABETIC = 2
    UppercaseAlphabetic = UPPERCASE_ALPHABETIC
    LOWERCASE_ALPHABETIC = 3
    LowercaseAlphabetic = LOWERCASE_ALPHABETIC
    ARABIC = 4
    Arabic = ARABIC
    ARABIC_ABJAD = 5
    ArabicAbjad = ARABIC_ABJAD
    ARABIC_ALPHA = 6
    ArabicAlpha = ARABIC_ALPHA
    ARABIC_DASH = 7
    ArabicDash = ARABIC_DASH
    BAHT_TEXT = 8
    BahtText = BAHT_TEXT
    CARD_TEXT = 9
    CardText = CARD_TEXT
    CHINESE_NUM1 = 10
    ChineseNum1 = CHINESE_NUM1
    CHINESE_NUM2 = 11
    ChineseNum2 = CHINESE_NUM2
    CHINESE_NUM3 = 12
    ChineseNum3 = CHINESE_NUM3
    CHOSUNG = 13
    Chosung = CHOSUNG
    CIRCLE_NUM = 14
    CircleNum = CIRCLE_NUM
    DB_CHAR = 15
    DBChar = DB_CHAR
    DB_NUM1 = 16
    DBNum1 = DB_NUM1
    DB_NUM2 = 17
    DBNum2 = DB_NUM2
    DB_NUM3 = 18
    DBNum3 = DB_NUM3
    DB_NUM4 = 19
    DBNum4 = DB_NUM4
    DOLLAR_TEXT = 20
    DollarText = DOLLAR_TEXT
    GANADA = 21
    Ganada = GANADA
    GB1 = 22
    GB2 = 23
    GB3 = 24
    GB4 = 25
    HEBREW1 = 26
    Hebrew1 = HEBREW1
    HEBREW2 = 27
    Hebrew2 = HEBREW2
    HEX = 28
    Hex = HEX
    HINDI_ARABIC = 29
    HindiArabic = HINDI_ARABIC
    HINDI_CARD_TEXT = 30
    HindiCardText = HINDI_CARD_TEXT
    HINDI_LETTER1 = 31
    HindiLetter1 = HINDI_LETTER1
    HINDI_LETTER2 = 32
    HindiLetter2 = HINDI_LETTER2
    IROHA = 33
    Iroha = IROHA
    KANJI_NUM1 = 34
    KanjiNum1 = KANJI_NUM1
    KANJI_NUM2 = 35
    KanjiNum2 = KANJI_NUM2
    KANJI_NUM3 = 36
    KanjiNum3 = KANJI_NUM3
    ORDINAL = 37
    Ordinal = ORDINAL
    ORD_TEXT = 38
    OrdText = ORD_TEXT
    UPPERCASE_ROMAN = 39
    UppercaseRoman = UPPERCASE_ROMAN
    LOWERCASE_ROMAN = 40
    LowercaseRoman = LOWERCASE_ROMAN
    SB_CHAR = 41
    SBChar = SB_CHAR
    THAI_ARABIC = 42
    ThaiArabic = THAI_ARABIC
    THAI_CARD_TEXT = 43
    ThaiCardText = THAI_CARD_TEXT
    THAI_LETTER = 44
    ThaiLetter = THAI_LETTER
    VIET_CARD_TEXT = 45
    VietCardText = VIET_CARD_TEXT
    ZODIAC1 = 46
    Zodiac1 = ZODIAC1
    ZODIAC2 = 47
    Zodiac2 = ZODIAC2
    ZODIAC3 = 48
    Zodiac3 = ZODIAC3
    CAPS = 49
    Caps = CAPS
    FIRST_CAP = 50
    FirstCap = FIRST_CAP
    LOWER = 51
    Lower = LOWER
    UPPER = 52
    Upper = UPPER
    CHAR_FORMAT = 53
    CharFormat = CHAR_FORMAT
    MERGE_FORMAT = 54
    MergeFormat = MERGE_FORMAT
    MERGE_FORMAT_INET = 55
    MergeFormatInet = MERGE_FORMAT_INET

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


GeneralFormat.name = _api.names({'AIUEO': 'Aiueo', 'ARABIC': 'Arabic', 'ARABIC_ABJAD': 'ArabicAbjad', 'ARABIC_ALPHA': 'ArabicAlpha', 'ARABIC_DASH': 'ArabicDash', 'BAHT_TEXT': 'BahtText', 'CAPS': 'Caps', 'CARD_TEXT': 'CardText', 'CHAR_FORMAT': 'CharFormat', 'CHINESE_NUM1': 'ChineseNum1', 'CHINESE_NUM2': 'ChineseNum2', 'CHINESE_NUM3': 'ChineseNum3', 'CHOSUNG': 'Chosung', 'CIRCLE_NUM': 'CircleNum', 'DB_CHAR': 'DBChar', 'DB_NUM1': 'DBNum1', 'DB_NUM2': 'DBNum2', 'DB_NUM3': 'DBNum3', 'DB_NUM4': 'DBNum4', 'DOLLAR_TEXT': 'DollarText', 'FIRST_CAP': 'FirstCap', 'GANADA': 'Ganada', 'HEBREW1': 'Hebrew1', 'HEBREW2': 'Hebrew2', 'HEX': 'Hex', 'HINDI_ARABIC': 'HindiArabic', 'HINDI_CARD_TEXT': 'HindiCardText', 'HINDI_LETTER1': 'HindiLetter1', 'HINDI_LETTER2': 'HindiLetter2', 'IROHA': 'Iroha', 'KANJI_NUM1': 'KanjiNum1', 'KANJI_NUM2': 'KanjiNum2', 'KANJI_NUM3': 'KanjiNum3', 'LOWER': 'Lower', 'LOWERCASE_ALPHABETIC': 'LowercaseAlphabetic', 'LOWERCASE_ROMAN': 'LowercaseRoman', 'MERGE_FORMAT': 'MergeFormat', 'MERGE_FORMAT_INET': 'MergeFormatInet', 'NONE': 'None_', 'ORD_TEXT': 'OrdText', 'ORDINAL': 'Ordinal', 'SB_CHAR': 'SBChar', 'THAI_ARABIC': 'ThaiArabic', 'THAI_CARD_TEXT': 'ThaiCardText', 'THAI_LETTER': 'ThaiLetter', 'UPPER': 'Upper', 'UPPERCASE_ALPHABETIC': 'UppercaseAlphabetic', 'UPPERCASE_ROMAN': 'UppercaseRoman', 'VIET_CARD_TEXT': 'VietCardText', 'ZODIAC1': 'Zodiac1', 'ZODIAC2': 'Zodiac2', 'ZODIAC3': 'Zodiac3'})
