from dotnet.encoding import DecoderFallbackBuffer


class DecoderReplacementFallBackBuffer(DecoderFallbackBuffer):
    def __init__(self, defaultString: str) -> None:
        super().__init__()
        units: list[str] = []
        for ch in defaultString:
            code = ord(ch)
            if code > 0xFFFF:
                code -= 0x10000
                units.append(chr(0xD800 + (code >> 10)))
                units.append(chr(0xDC00 + (code & 0x3FF)))
            else:
                units.append(ch)
        self.__buffer: list[str] = units
        self.__index: int = 0

    def fallback(self, bytesUnknown: list[int], index: int) -> bool:
        if isinstance(bytesUnknown, (bytes, bytearray, memoryview)):
            bytesUnknown = list(bytesUnknown)
        self.__index = 0
        return True

    def get_next_char(self) -> str:
        if self.__index < len(self.__buffer):
            ch = self.__buffer[self.__index]
            self.__index += 1
            return ch
        else:
            return '\0'

    def move_previous(self) -> bool:
        return False

    @property
    def remaining(self) -> int:
        return len(self.__buffer) - self.__index