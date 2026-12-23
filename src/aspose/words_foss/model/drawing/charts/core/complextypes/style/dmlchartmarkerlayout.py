from __future__ import annotations

import copy
from typing import Any

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.dmlchartsenum import dml_to_marker_style
else:
    dml_to_marker_style = _lazy_import(globals(), 'dml_to_marker_style', 'aspose.words_foss.rw.dml.dmlchartsenum', 'dml_to_marker_style')


class DmlChartMarkerLayout:
    def __init__(self) -> None:
        self.__symbol: str = None
        self.__size: int = 0

    def clone(self) -> DmlChartMarkerLayout:
        return copy.copy(self)

    @property
    def marker_symbol(self) -> Any:
        return dml_to_marker_style(self.__symbol)

    @property
    def size(self) -> int:
        return self.__size

    @size.setter
    def size(self, value: int) -> None:
        self.__size = value

    @property
    def symbol(self) -> str:
        return self.__symbol

    @symbol.setter
    def symbol(self, value: str) -> None:
        self.__symbol = value