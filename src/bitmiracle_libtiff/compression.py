import enum


class Compression(enum.IntEnum):
    NONE = 1
    CCITTRLE = 2
    CCITTFAX3 = 3
    CCITTFAX4 = 4
    LZW = 5
    JPEG = 7

    # a C# enum cast accepts any integer: keep the number, without a name
    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        pseudo = int.__new__(cls, value)
        pseudo._name_ = None
        pseudo._value_ = value
        return pseudo
