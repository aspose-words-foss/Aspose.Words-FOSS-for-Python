from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.guides.dmlformula import DmlFormula
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.guides import dmlformulahelper
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
    from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    dmlformulahelper = _lazy_import(globals(), 'dmlformulahelper', 'aspose.words_foss.model.drawing.core.dml.guides', 'dmlformulahelper')


class DmlThreeArgumentFormula(DmlFormula):
    @overload
    def __init__(self, formulaParts: list[str], callback: IDmlThreeArgumentFormulaCallback, /) -> None: ...
    @overload
    def __init__(self, formulaParts: list[str], callback: IDmlThreeArgumentFormulaCallback, source: str, /) -> None: ...
    def __init__(self, formulaParts: list[str], callback: IDmlThreeArgumentFormulaCallback, source: str = ..., /) -> None:
        super().__init__()
        if len(formulaParts) < 4:
            raise ArgumentOutOfRangeException("formulaParts", "Wrong number of formula parts.")
        self.__x: str = formulaParts[1]
        self.__y: str = formulaParts[2]
        self.__z: str = formulaParts[3]
        self.__callback: IDmlThreeArgumentFormulaCallback = callback
        if source is not ...:
            self.source = source

    def calculate(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        x = dmlformulahelper.get_value(self.__x, guideValueProvider)
        y = dmlformulahelper.get_value(self.__y, guideValueProvider)
        z = dmlformulahelper.get_value(self.__z, guideValueProvider)
        return self.__callback.calculate(x, y, z)

    @property
    def x(self) -> str:
        return self.__x

    @x.setter
    def x(self, value: str) -> None:
        self.__x = value

    @property
    def y(self) -> str:
        return self.__y

    @y.setter
    def y(self, value: str) -> None:
        self.__y = value

    @property
    def z(self) -> str:
        return self.__z

    @z.setter
    def z(self, value: str) -> None:
        self.__z = value