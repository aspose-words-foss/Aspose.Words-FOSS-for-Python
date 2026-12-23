from enum import IntEnum


class ReadState(IntEnum):
    Initial = 0
    Interactive = 1
    Error = 2
    EndOfFile = 3
    Closed = 4

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
