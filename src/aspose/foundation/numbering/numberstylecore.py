# generated from process group numberstylecore
from __future__ import annotations
from enum import IntEnum

class NumberStyleCore(IntEnum):

    None_ = 0
    Arabic = 1
    UppercaseRoman = 2
    LowercaseRoman = 3
    UppercaseLetter = 4
    LowercaseLetter = 5
    Ordinal = 6
    Number = 7
    OrdinalText = 8
    Hex = 9
    ChicagoManual = 10
    Kanji = 11
    KanjiDigit = 12
    AiueoHalfWidth = 13
    IrohaHalfWidth = 14
    ArabicFullWidth = 15
    ArabicHalfWidth = 16
    KanjiTraditional = 17
    KanjiTraditional2 = 18
    NumberInCircle = 19
    DecimalFullWidth = 20
    Aiueo = 21
    Iroha = 22
    LeadingZero = 23
    LeadingZero2 = 24
    LeadingZero3 = 25
    LeadingZero4 = 26
    Bullet = 27
    Ganada = 28
    Chosung = 29
    GB1 = 30
    GB2 = 31
    GB3 = 32
    GB4 = 33
    Zodiac1 = 34
    Zodiac2 = 35
    Zodiac3 = 36
    TradChinNum1 = 37
    TradChinNum2 = 38
    TradChinNum3 = 39
    TradChinNum4 = 40
    SimpChinNum1 = 41
    SimpChinNum2 = 42
    SimpChinNum3 = 43
    SimpChinNum4 = 44
    HanjaRead = 45
    HanjaReadDigit = 46
    Hangul = 47
    Hanja = 48
    Hebrew1 = 49
    Arabic1 = 50
    Hebrew2 = 51
    Arabic2 = 52
    HindiLetter1 = 53
    HindiLetter2 = 54
    HindiArabic = 55
    HindiCardinalText = 56
    ThaiLetter = 57
    ThaiArabic = 58
    ThaiCardinalText = 59
    VietCardinalText = 60
    NumberInDash = 61
    LowercaseRussian = 62
    UppercaseRussian = 63

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
