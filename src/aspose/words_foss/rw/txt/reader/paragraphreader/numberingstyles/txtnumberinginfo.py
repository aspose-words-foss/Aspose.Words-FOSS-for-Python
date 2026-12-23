from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from aspose.foundation.base import stringutil
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')


class TxtNumberingInfo:
    @overload
    def __init__(self, numbers: list[str], text: str, /) -> None: ...
    @overload
    def __init__(self, number: str, text: str, /) -> None: ...
    def __init__(self, numbers: list[str] | str, text: str, /) -> None:
        if isinstance(numbers, str):
            self.__numbers: list[str] = [numbers]
            self.__text: str = text
        else:
            if numbers is None:
                raise ArgumentNullException("numbers")
            self.__numbers = numbers
            self.__text = text

    @property
    def numbers(self) -> list[str]:
        return self.__numbers

    @property
    def text(self) -> str:
        return self.__text