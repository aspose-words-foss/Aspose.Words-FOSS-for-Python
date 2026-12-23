from dotnet.exceptions import ArgumentException


class EncoderFallbackException(ArgumentException):

    dotnet_name = "System.Text.EncoderFallbackException"

    def __init__(self, message=None, innerException=None):
        super().__init__("Value does not fall within the expected range." if message is None else message,
                         innerException)
        self._char_unknown = "\x00"
        self._char_unknown_high = "\x00"
        self._char_unknown_low = "\x00"
        self._index = 0
        self.h_result = -2147024809

    @classmethod
    def _of(cls, units, index):
        if len(units) == 2:
            point = 0x10000 + ((units[0] - 0xD800) << 10) + units[1] - 0xDC00
        else:
            point = units[0]
        e = cls(f"Unable to translate Unicode character \\\\u{point:04X} at index {index} to specified code page.")
        if len(units) == 2:
            e._char_unknown_high = chr(units[0])
            e._char_unknown_low = chr(units[1])
        else:
            e._char_unknown = chr(units[0])
        e._index = index
        return e

    @property
    def char_unknown(self):
        return self._char_unknown

    @property
    def char_unknown_high(self):
        return self._char_unknown_high

    @property
    def char_unknown_low(self):
        return self._char_unknown_low

    @property
    def index(self):
        return self._index

    def is_unknown_surrogate(self):
        return self._char_unknown_high != "\x00"
