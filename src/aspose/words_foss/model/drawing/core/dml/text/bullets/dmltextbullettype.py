# generated from process group dmltextbullettype
from __future__ import annotations
from enum import IntEnum

class DmlTextBulletType(IntEnum):

    None_ = 0
    Picture = 1
    Char = 2
    AlphaLcParenBoth = 3
    AlphaUcParenBoth = 4
    AlphaLcParenR = 5
    AlphaUcParenR = 6
    AlphaLcPeriod = 7
    AlphaUcPeriod = 8
    ArabicParenBoth = 9
    ArabicParenR = 10
    ArabicPeriod = 11
    ArabicPlain = 12
    RomanLcParenBoth = 13
    RomanUcParenBoth = 14
    RomanLcParenR = 15
    RomanUcParenR = 16
    RomanLcPeriod = 17
    RomanUcPeriod = 18
    CircleNumDbPlain = 19
    CircleNumWdBlackPlain = 20
    CircleNumWdWhitePlain = 21
    ArabicDbPeriod = 22
    ArabicDbPlain = 23
    Ea1ChsPeriod = 24
    Ea1ChsPlain = 25
    Ea1ChtPeriod = 26
    Ea1ChtPlain = 27
    Ea1JpnChsDbPeriod = 28
    Ea1JpnKorPlain = 29
    Ea1JpnKorPeriod = 30
    Arabic1Minus = 31
    Arabic2Minus = 32
    Hebrew2Minus = 33
    ThaiAlphaPeriod = 34
    ThaiAlphaParenR = 35
    ThaiAlphaParenBoth = 36
    ThaiNumPeriod = 37
    ThaiNumParenR = 38
    ThaiNumParenBoth = 39
    HindiAlphaPeriod = 40
    HindiNumPeriod = 41
    HindiNumParenR = 42
    HindiAlpha1Period = 43

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
