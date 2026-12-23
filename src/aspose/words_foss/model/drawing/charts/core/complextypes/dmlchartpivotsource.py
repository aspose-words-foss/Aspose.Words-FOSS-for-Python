from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource


class DmlChartPivotSource(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__fmt_id: int = 0
        self.__name = None

    def clone(self) -> DmlChartPivotSource:
        lhs: DmlChartPivotSource = copy.copy(self)
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def fmt_id(self) -> int:
        return self.__fmt_id

    @fmt_id.setter
    def fmt_id(self, value: int) -> None:
        self.__fmt_id = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value