# generated from process group mailmergelegacyseparator
from __future__ import annotations
from enum import IntEnum

class MailMergeLegacySeparator(IntEnum):

    None_ = 0
    Enter = 2
    Tab = 6
    Comma = 10
    Dot = 11
    Exclamation = 12
    Sharp = 13
    Dollar = 14
    Percent = 15
    Ampersand = 16
    ParenthesisLeft = 17
    ParenthesisRight = 18
    Asterisk = 19
    Plus = 20
    Minus = 21
    SlashForward = 22
    Colon = 23
    Semicolon = 24
    LessThan = 25
    Equals = 26
    GreaterThan = 27
    QuestionMark = 28
    CommercialAt = 29
    BracketLeft = 30
    BracketRight = 31
    Power = 33
    Underscore = 34
    Apostrophe = 35
    CurlyBracketLeft = 36
    CurlyBracketRight = 37
    Bar = 38
    Tild = 39
    FieldEnd = 70
    TableCell = 71
    TableRow = 72

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
