from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties


class DefaultShapeDefinition:
    def __init__(self) -> None:
        self.__shape_pr: "DefaultShapeProperties" = None
        self.__text_body_pr: DmlTextBodyProperties = None
        self.__list_styles: "DmlTextListStyles" = None
        self.__style: DmlShapeStyle = None

    @property
    def list_styles(self) -> "DmlTextListStyles":
        return self.__list_styles

    @list_styles.setter
    def list_styles(self, value: "DmlTextListStyles") -> None:
        self.__list_styles = value

    @property
    def shape_pr(self) -> "DefaultShapeProperties":
        return self.__shape_pr

    @shape_pr.setter
    def shape_pr(self, value: "DefaultShapeProperties") -> None:
        self.__shape_pr = value

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value

    @property
    def text_body_pr(self) -> DmlTextBodyProperties:
        return self.__text_body_pr

    @text_body_pr.setter
    def text_body_pr(self, value: DmlTextBodyProperties) -> None:
        self.__text_body_pr = value