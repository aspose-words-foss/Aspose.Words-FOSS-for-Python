from enum import IntEnum


class DigitShapes(IntEnum):
    Context = 0
    None_ = 1
    NativeNational = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
