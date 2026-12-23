# generated from process group markdownfeaturesignificance
from __future__ import annotations
from enum import IntEnum

class MarkdownFeatureSignificance(IntEnum):

    Low = 1
    Medium = 2
    Big = 3

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
