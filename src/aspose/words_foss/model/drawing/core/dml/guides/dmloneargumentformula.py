from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.guides.dmlformula import DmlFormula
from aspose.words_foss.model.drawing.core.dml.guides.dmlformulahelper import get_value
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
    from aspose.words_foss.model.drawing.core.dml.guides.idmloneargumentformulacallback import IDmlOneArgumentFormulaCallback
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class DmlOneArgumentFormula(DmlFormula):
    @overload
    def __init__(self, formulaParts: list[str], callback: IDmlOneArgumentFormulaCallback, /) -> None: ...
    @overload
    def __init__(self, formulaParts: list[str], callback: IDmlOneArgumentFormulaCallback, source: str, /) -> None: ...
    def __init__(self, formulaParts: list[str], callback: IDmlOneArgumentFormulaCallback, source: str = ..., /) -> None:
        super().__init__()
        if len(formulaParts) < 2:
            raise ArgumentOutOfRangeException("formulaParts", "Wrong number of formula parts.")
        self.__x: str = formulaParts[1]
        self.__callback: IDmlOneArgumentFormulaCallback = callback
        if source is not ...:
            self.source = source

    def calculate(self, guideValueProvider: IDmlGuideValueProvider) -> float:
        x = get_value(self.x, guideValueProvider)
        return self.__callback.calculate(x)

    @property
    def x(self) -> str:
        return self.__x

    @x.setter
    def x(self, value: str) -> None:
        self.__x = value