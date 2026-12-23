from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrambackground import DmlDiagramBackground
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramconnection import DmlDiagramConnection
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagrampoint import DmlDiagramPoint
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramwholeformatting import DmlDiagramWholeFormatting

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class DmlDiagramDataModel(DmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__use_default: bool = False
        self.__point_list: list[DmlDiagramPoint] = None
        self.__connection_list: list[DmlDiagramConnection] = None
        self.__drawing: 'ShapeBase' = None
        self.__whole_formatting: DmlDiagramWholeFormatting = None
        self.__background: DmlDiagramBackground = None
        self.__drawing_id: str = None
        self.__cold_rendered_drawing: bool = False

    @property
    def background(self) -> DmlDiagramBackground:
        return self.__background

    @background.setter
    def background(self, value: DmlDiagramBackground) -> None:
        self.__background = value

    @property
    def cold_rendered_drawing(self) -> bool:
        return self.__cold_rendered_drawing

    @cold_rendered_drawing.setter
    def cold_rendered_drawing(self, value: bool) -> None:
        self.__cold_rendered_drawing = value

    @property
    def connection_list(self) -> list[DmlDiagramConnection]:
        return self.__connection_list

    @connection_list.setter
    def connection_list(self, value: list[DmlDiagramConnection]) -> None:
        self.__connection_list = value

    @property
    def drawing(self) -> 'ShapeBase':
        return self.__drawing

    @drawing.setter
    def drawing(self, value: 'ShapeBase') -> None:
        self.__drawing = value

    @property
    def drawing_id(self) -> str:
        return self.__drawing_id

    @drawing_id.setter
    def drawing_id(self, value: str) -> None:
        self.__drawing_id = value

    @property
    def point_list(self) -> list[DmlDiagramPoint]:
        return self.__point_list

    @point_list.setter
    def point_list(self, value: list[DmlDiagramPoint]) -> None:
        self.__point_list = value

    @property
    def use_default(self) -> bool:
        return self.__use_default

    @use_default.setter
    def use_default(self, value: bool) -> None:
        self.__use_default = value

    @property
    def whole_formatting(self) -> DmlDiagramWholeFormatting:
        return self.__whole_formatting

    @whole_formatting.setter
    def whole_formatting(self, value: DmlDiagramWholeFormatting) -> None:
        self.__whole_formatting = value