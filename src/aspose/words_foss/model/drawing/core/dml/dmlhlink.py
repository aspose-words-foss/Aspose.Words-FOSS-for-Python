from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource


class DmlHlink(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__id: str = None
        self.__target_frame: str = None
        self.__tooltip: str = None

    def clone(self) -> DmlHlink:
        lhs = copy.copy(self)
        lhs.extensions = lhs.clone_extensions()
        return lhs

    @property
    def id(self) -> str:
        return self.__id

    @id.setter
    def id(self, value: str) -> None:
        self.__id = value

    @property
    def target_frame(self) -> str:
        return self.__target_frame

    @target_frame.setter
    def target_frame(self, value: str) -> None:
        self.__target_frame = value

    @property
    def tooltip(self) -> str:
        return self.__tooltip

    @tooltip.setter
    def tooltip(self, value: str) -> None:
        self.__tooltip = value