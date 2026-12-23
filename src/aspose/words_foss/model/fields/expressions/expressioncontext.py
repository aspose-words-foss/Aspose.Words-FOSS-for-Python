def _utf16_units(text: str) -> list[str]:
    data = text.encode("utf-16-le", "surrogatepass")
    return [chr(data[i] | (data[i + 1] << 8)) for i in range(0, len(data), 2)]


def _is_white_space(c: str) -> bool:
    code = ord(c)
    if code <= 0xFF:
        return c in "\t\n\x0b\x0c\r \x85\xa0"
    return 0x2000 <= code <= 0x200A or code in (0x1680, 0x2028, 0x2029, 0x202F, 0x205F, 0x3000)


class ExpressionContext:
    def __init__(self, expression: str) -> None:
        self.__expression = expression
        self.__units = [] if expression is None else _utf16_units(expression)
        self.__position = 0

    def compare_and_advance_if_successful(self, s: str) -> bool:
        wanted = _utf16_units(s)
        if self.__expression is None:
            return False
        if self.__position > len(self.__units):
            raise IndexError("Index and length must refer to a location within the string.")
        end = self.__position + len(wanted)
        if end > len(self.__units):
            return False
        if self.__units[self.__position:end] != wanted:
            return False
        self.__position += len(wanted)
        return True

    @property
    def current_char(self) -> str:
        if not 0 <= self.__position < len(self.__units):
            raise IndexError("Index was outside the bounds of the array.")
        return self.__units[self.__position]

    @property
    def expression(self) -> str:
        return self.__expression

    def find_any(self, searchChars: list[str]) -> bool:
        if self.__position > len(self.__units):
            raise IndexError("Index was out of range. Must be non-negative and less than the size of the collection.")
        wanted = set(searchChars)
        for index in range(self.__position, len(self.__units)):
            if self.__units[index] in wanted:
                self.__position = index
                return True
        self.__position = len(self.__units)
        return False

    @property
    def is_eof(self) -> bool:
        return self.__expression is None or self.__position >= len(self.__units)

    def next_char(self) -> None:
        self.__position += 1

    @property
    def position(self) -> int:
        return self.__position

    @position.setter
    def position(self, value: int) -> None:
        self.__position = value

    def skip_whitespace(self) -> None:
        while not self.is_eof and _is_white_space(self.current_char):
            self.next_char()