from __future__ import annotations

import copy as _copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramlayoutnodecontentitem import DmlDiagramLayoutNodeContentItem


class DmlOtherwise(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__name: str = None
        self.__content: list[DmlDiagramLayoutNodeContentItem] = None

    @property
    def content(self) -> list[DmlDiagramLayoutNodeContentItem]:
        return self.__content

    @content.setter
    def content(self, value: list[DmlDiagramLayoutNodeContentItem]) -> None:
        self.__content = value

    def deep_copy(self) -> DmlOtherwise:
        copy = _copy.copy(self)
        copy.content = [item.deep_copy() for item in self.content]
        return copy

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value