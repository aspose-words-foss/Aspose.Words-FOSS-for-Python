from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.math.mathmatrixcolumnpr import MathMatrixColumnPr
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    MathMatrixColumnPr = _lazy_import(globals(), 'MathMatrixColumnPr', 'aspose.words_foss.model.math.mathmatrixcolumnpr', 'MathMatrixColumnPr')


class MathMatrixColumnPrCollection:
    def __init__(self) -> None:
        self.__children: list[MathMatrixColumnPr] = []

    @overload
    def add(self, matrixColumnPr: MathMatrixColumnPr, /) -> None: ...
    @overload
    def add(self, matrixColumnPr: MathMatrixColumnPr, count: int, /) -> None: ...
    def add(self, matrixColumnPr: MathMatrixColumnPr, count: int = ..., /) -> None:
        if count is Ellipsis:
            count = 1
        for _ in range(count):
            self.__children.append(matrixColumnPr.clone())

    def clone(self) -> MathMatrixColumnPrCollection:
        lhs = MathMatrixColumnPrCollection()
        for i in range(self.count):
            lhs.add(self[i].clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__children)

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__children):
            raise ArgumentOutOfRangeException()
        del self.__children[index]

    def remove_from_the_end(self) -> None:
        self.remove_at(self.count - 1)

    def validate_collection(self, nColumns: int) -> None:
        difference = self.count - nColumns
        if difference > 0:
            for _ in range(difference):
                self.remove_from_the_end()
        elif difference < 0:
            for _ in range(-difference):
                self.add(MathMatrixColumnPr())

    def __getitem__(self, i: int) -> MathMatrixColumnPr:
        if not 0 <= i < len(self.__children):
            raise ArgumentOutOfRangeException()
        return self.__children[i]