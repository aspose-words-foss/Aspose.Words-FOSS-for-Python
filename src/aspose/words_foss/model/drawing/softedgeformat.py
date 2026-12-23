from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.isoftedge import ISoftEdge


class SoftEdgeFormat:
    def __init__(self, parent: ISoftEdge) -> None:
        self.__parent: ISoftEdge = parent

    @property
    def radius(self) -> float:
        return self.__parent.edge_radius

    @radius.setter
    def radius(self, value: float) -> None:
        self.__parent.edge_radius = value

    def remove(self) -> None:
        self.__parent.remove_soft_edge()