from typing import overload

from dotnet.encoding import EncoderFallbackBuffer


class EncoderErrorFallBackBuffer(EncoderFallbackBuffer):
    def __init__(self) -> None:
        super().__init__()
        self.__is_error: bool = False

    @overload
    def fallback(self, charUnknown: str, index: int, /) -> bool: ...
    @overload
    def fallback(self, charUnknownHigh: str, charUnknownLow: str, index: int, /) -> bool: ...
    def fallback(self, charUnknown: str, index: int | str, index_3: int = ..., /) -> bool:
        # this method is executed only if error occurs.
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