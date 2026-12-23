from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class DmlDiagramNodeCount:
    def __init__(self, value: int) -> None:
        if value < -1:
            raise ArgumentException("Unexpected value.")

        self.__value: int = value

    @property
    def value(self) -> int:
        return self.__value