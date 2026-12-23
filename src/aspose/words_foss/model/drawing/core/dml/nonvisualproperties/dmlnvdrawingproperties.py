from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlhlink import DmlHlink


class DmlNvDrawingProperties(DmlExtensionListSource):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, id: int, name: str, /) -> None: ...
    def __init__(self, id: int = ..., name: str = ..., /) -> None:
        super().__init__()
        self.__id: int = 0
        self.__hidden: bool = False
        self.__name: str = None
        self.__title: str = None
        self.__description: str = None
        self.__hlink_click: DmlHlink = None
        self.__hlink_hover: DmlHlink = None
        if id is not ...:
            self.__id = id
        if name is not ...:
            self.__name = name

    def clone(self) -> DmlNvDrawingProperties:
        lhs = copy.copy(self)
        lhs.extensions = self.clone_extensions()
        return lhs

    @property
    def description(self) -> str:
        return self.__description

    @description.setter
    def description(self, value: str) -> None:
        self.__description = value

    @property
    def hidden(self) -> bool:
        return self.__hidden

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self.__hidden = value

    @property
    def hlink_click(self) -> DmlHlink:
        return self.__hlink_click

    @hlink_click.setter
    def hlink_click(self, value: DmlHlink) -> None:
        self.__hlink_click = value

    @property
    def hlink_hover(self) -> DmlHlink:
        return self.__hlink_hover

    @hlink_hover.setter
    def hlink_hover(self, value: DmlHlink) -> None:
        self.__hlink_hover = value

    @property
    def id(self) -> int:
        return self.__id

    @id.setter
    def id(self, value: int) -> None:
        self.__id = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str) -> None:
        self.__title = value