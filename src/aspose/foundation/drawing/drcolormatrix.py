from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import IndexOutOfRangeException
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')


class DrColorMatrix:
    ColorMatrixSize: int = 5

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, colorMatrix: list[list[float]], /) -> None: ...
    @overload
    def __init__(self, initializeWithIdentityMatrix: bool, /) -> None: ...
    def __init__(self, colorMatrix: list[list[float]] | bool = ..., /) -> None:
        size = DrColorMatrix.ColorMatrixSize
        self.__color_matrix: list[list[float]] = [[0.0] * size for _ in range(size)]
        if colorMatrix is ... or (isinstance(colorMatrix, bool) and colorMatrix):
            # DrColorMatrix() is this(true): the diagonal values are ones.
            for i in range(size):
                self.__color_matrix[i][i] = 1.0
        elif not isinstance(colorMatrix, bool):
            # DrColorMatrix(float[][]) copies the values; DrColorMatrix(false) leaves zeros.
            for row in range(size):
                if not 0 <= row < len(colorMatrix):
                    raise IndexOutOfRangeException()
                source_row = colorMatrix[row]
                for col in range(size):
                    if not 0 <= col < len(source_row):
                        raise IndexOutOfRangeException()
                    self.__color_matrix[row][col] = source_row[col]

    @property
    def is_identity_matrix(self) -> bool:
        for i in range(DrColorMatrix.ColorMatrixSize):
            for j in range(DrColorMatrix.ColorMatrixSize):
                elementValue = self.__color_matrix[i][j]
                if (i == j and elementValue != 1.0) or (i != j and elementValue != 0.0):
                    return False
        return True

    @staticmethod
    def multiply(leftMatrix: DrColorMatrix, rightMatrix: DrColorMatrix) -> DrColorMatrix:
        if leftMatrix is None:
            raise ArgumentNullException("leftMatrix")
        if rightMatrix is None:
            raise ArgumentNullException("rightMatrix")

        productMatrix = DrColorMatrix(False)
        for i in range(DrColorMatrix.ColorMatrixSize):
            for j in range(DrColorMatrix.ColorMatrixSize):
                for k in range(DrColorMatrix.ColorMatrixSize):
                    productMatrix.__color_matrix[i][j] += (
                        leftMatrix.__color_matrix[i][k] * rightMatrix.__color_matrix[k][j]
                    )
        return productMatrix

    def __getitem__(self, rowIndex: int, columnIndex: int) -> float:
        if not 0 <= rowIndex < DrColorMatrix.ColorMatrixSize:
            raise IndexOutOfRangeException()
        if not 0 <= columnIndex < DrColorMatrix.ColorMatrixSize:
            raise IndexOutOfRangeException()
        return self.__color_matrix[rowIndex][columnIndex]

    def __setitem__(self, rowIndex: int, columnIndex: int, value: float) -> None:
        if (
            rowIndex > DrColorMatrix.ColorMatrixSize - 1
            or columnIndex > DrColorMatrix.ColorMatrixSize - 1
        ):
            raise ArgumentOutOfRangeException("DrColorMatrix has size 5x5.")
        if not 0 <= rowIndex < DrColorMatrix.ColorMatrixSize:
            raise IndexOutOfRangeException()
        if not 0 <= columnIndex < DrColorMatrix.ColorMatrixSize:
            raise IndexOutOfRangeException()
        self.__color_matrix[rowIndex][columnIndex] = value