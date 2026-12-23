from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.guides.dmlformula import DmlFormula
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.guides import dmlformulahelper
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
    from aspose.words_foss.model.drawing.core.dml.guides.idmltwoargumentformulacallback import IDmlTwoArgumentFormulaCallback
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    dmlformulahelper = _lazy_import(globals(), 'dmlformulahelper', 'aspose.words_foss.model.drawing.core.dml.guides', 'dmlformulahelper')


class DmlTwoArgumentFormula(DmlFormula):
    @overload
    def __init__(self, formulaParts: list[str], callback: IDmlTwoArgumentFormulaCallback, /) -> None: ...

    @overload
    def __init__(self, formulaParts: list[str], callback: IDmlTwoArgumentFormulaCallback, source: str, /) -> None: ...

    def __init__(self, formulaParts: list[str], callback: IDmlTwoArgumentFormulaCallback, source: str = ..., /) -> None:
        super().__init__()
        if len(formulaParts) < 3:
            raise ArgumentOutOfRangeException("formulaParts", "Wrong number of formula parts.")
        self.__x: str = formulaParts[1]
        self.__y: str = formulaParts[2]
        self.__callback: IDmlTwoArgumentFormulaCallback = callback
        if source is not ...:
            self.source = source

    def calculate(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        x = dmlformulahelper.get_value(self.x, guideValueProvider)
        y = dmlformulahelper.get_value(self.y, guideValueProvider)
        return self.__callback.calculate(x, y)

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