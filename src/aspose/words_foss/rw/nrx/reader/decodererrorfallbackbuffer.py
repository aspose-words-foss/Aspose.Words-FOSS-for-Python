from dotnet.encoding import DecoderFallbackBuffer


class DecoderErrorFallbackBuffer(DecoderFallbackBuffer):
    def __init__(self) -> None:
        super().__init__()
        self.__is_error: bool = False

    def fallback(self, bytesUnknown: list[int], index: int) -> bool:
        # this method is executed only if error occurs.
        if isinstance(bytesUnknown, (bytes, bytearray, memoryview)):
            bytesUnknown = list(bytesUnknown)
        self.__is_error = True
        return False

    def get_next_char(self) -> str:
        return '\0'

    @property
    def is_error(self) -> bool:
        return self.__is_error

    def move_previous(self) -> bool:
        return False

    @property
    def remaining(self) -> int:
        return 0