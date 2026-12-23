from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlcolorapplicationmethod import DmlColorApplicationMethod
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhuedirection import DmlHueDirection
else:
    DmlColorApplicationMethod = _lazy_import(globals(), 'DmlColorApplicationMethod', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlcolorapplicationmethod', 'DmlColorApplicationMethod')
    DmlHueDirection = _lazy_import(globals(), 'DmlHueDirection', 'aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlhuedirection', 'DmlHueDirection')


class DmlDiagramColors:
    def __init__(self) -> None:
        self.__hue_direction: DmlHueDirection = DmlHueDirection.Clockwise
        self.__color_application_method: DmlColorApplicationMethod = DmlColorApplicationMethod.Span
        self.__colors: list[DmlColor] = None

    @property
    def color_application_method(self) -> DmlColorApplicationMethod:
        return self.__color_application_method

    @color_application_method.setter
    def color_application_method(self, value: DmlColorApplicationMethod) -> None:
        self.__color_application_method = value

    @property
    def colors(self) -> list[DmlColor]:
        return self.__colors

    @colors.setter
    def colors(self, value: list[DmlColor]) -> None:
        self.__colors = value

    @property
    def hue_direction(self) -> DmlHueDirection:
        return self.__hue_direction

    @hue_direction.setter
    def hue_direction(self, value: DmlHueDirection) -> None:
        self.__hue_direction = value

    @property
    def is_empty(self) -> bool:
        return self.__colors is None or len(self.__colors) == 0