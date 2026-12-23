# generated from process group tokentype
from __future__ import annotations
from enum import IntEnum

class TokenType(IntEnum):

    EndOfText = 0
    Error = 1
    Whitespace = 2
    OpenParenthesis = 3
    CloseParenthesis = 4
    Not = 5
    And = 6
    Or = 7
    Identifier = 8
    Version = 9

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
