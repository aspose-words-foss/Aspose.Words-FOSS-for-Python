from __future__ import annotations

import enum
import operator


class ExtraSample(enum.IntEnum):
    """Values of the EXTRASAMPLES tag: what an extra channel of a pixel holds."""

    UNSPECIFIED = 0
    ASSOCALPHA = 1
    UNASSALPHA = 2

    @classmethod
    def _missing_(cls, value: object) -> ExtraSample | None:
        # A C# cast keeps any integer, so an unlisted one becomes a nameless member.
        try:
            number = operator.index(value)
        except TypeError:
            return None
        pseudo = int.__new__(cls, number)
        pseudo._name_ = None
        pseudo._value_ = number
        return cls._value2member_map_.setdefault(number, pseudo)
