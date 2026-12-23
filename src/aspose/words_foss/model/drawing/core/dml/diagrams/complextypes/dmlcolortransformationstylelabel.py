from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmldiagramcolors import DmlDiagramColors


class DmlColorTransformationStyleLabel(DmlExtensionListSource):

    def __init__(self) -> None:
        super().__init__()
        self.__name: str = None  # type: ignore[assignment]
        self.__fill_color_list: DmlDiagramColors = None  # type: ignore[assignment]
        self.__line_color_list: DmlDiagramColors = None  # type: ignore[assignment]
        self.__effect_color_list: DmlDiagramColors = None  # type: ignore[assignment]
        self.__text_line_color_list: DmlDiagramColors = None  # type: ignore[assignment]
        self.__text_fill_color_list: DmlDiagramColors = None  # type: ignore[assignment]
        self.__text_effect_color_list: DmlDiagramColors = None  # type: ignore[assignment]

    @property
    def effect_color_list(self) -> DmlDiagramColors:
        return self.__effect_color_list

    @effect_color_list.setter
    def effect_color_list(self, value: DmlDiagramColors) -> None:
        self.__effect_color_list = value

    @property
    def fill_color_list(self) -> DmlDiagramColors:
        return self.__fill_color_list

    @fill_color_list.setter
    def fill_color_list(self, value: DmlDiagramColors) -> None:
        self.__fill_color_list = value

    @property
    def line_color_list(self) -> DmlDiagramColors:
        return self.__line_color_list

    @line_color_list.setter
    def line_color_list(self, value: DmlDiagramColors) -> None:
        self.__line_color_list = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    @property
    def text_effect_color_list(self) -> DmlDiagramColors:
        return self.__text_effect_color_list

    @text_effect_color_list.setter
    def text_effect_color_list(self, value: DmlDiagramColors) -> None:
        self.__text_effect_color_list = value

    @property
    def text_fill_color_list(self) -> DmlDiagramColors:
        return self.__text_fill_color_list

    @text_fill_color_list.setter
    def text_fill_color_list(self, value: DmlDiagramColors) -> None:
        self.__text_fill_color_list = value

    @property
    def text_line_color_list(self) -> DmlDiagramColors:
        return self.__text_line_color_list

    @text_line_color_list.setter
    def text_line_color_list(self, value: DmlDiagramColors) -> None:
        self.__text_line_color_list = value