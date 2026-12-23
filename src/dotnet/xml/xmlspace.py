from enum import IntEnum


class XmlSpace(IntEnum):
    None_ = 0
    Default = 1
    Preserve = 2

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
