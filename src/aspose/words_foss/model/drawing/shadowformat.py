from __future__ import annotations
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.model.drawing.core.ishadow import IShadow
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
else:
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class ShadowFormat:
    def __init__(self, parent: IShadow) -> None:
        self.__parent: IShadow = parent

    def clear(self) -> None:
        self.__parent.remove_shadow()

    @property
    def color(self) -> Color:
        return self.__parent.shadow_colors

    @color.setter
    def color(self, value: Color) -> None:
        self.__parent.shadow_colors = value

    @property
    def transparency(self) -> float:
        return self.__parent.shadow_transparency

    @transparency.setter
    def transparency(self, value: float) -> None:
        self.__parent.shadow_transparency = value

    @property
    def type_(self) -> ShadowType:
        return self.__parent.shadow_type

    @type_.setter
    def type_(self, value: ShadowType) -> None:
        if self.__parent.shadow_type != value:
            self.__parent.shadow_type = value

    @property
    def visible(self) -> bool:
        return self.__parent.visible

    @visible.setter
    def visible(self, value: bool) -> None:
        raise NotImplementedException()

    type = type_
