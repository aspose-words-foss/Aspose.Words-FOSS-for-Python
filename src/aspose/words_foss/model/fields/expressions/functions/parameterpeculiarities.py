# generated from process group parameterpeculiarities
from __future__ import annotations
from enum import IntFlag

class ParameterPeculiarities(IntFlag):

    None_ = 0
    Number = 1
    Fractional = 2
    Negative = 4
    CurrencyAtStart = 8
    CurrencyAtEnd = 16
    SpaceBefore = 32
    SpaceAfter = 64
    ContainsOperator = 128
