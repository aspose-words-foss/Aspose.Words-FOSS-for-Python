from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramcolortransform import DmlDiagramColorTransform
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramdatamodel import DmlDiagramDataModel
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramlayout import DmlDiagramLayout
    from aspose.words_foss.model.drawing.core.dml.diagrams.dmldiagramstyledefinition import DmlDiagramStyleDefinition
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')


class DmlDiagram(DmlNode, IDmlCommonShapePrSource):
    def __init__(self) -> None:
        super().__init__()
        self.__layout: DmlDiagramLayout = None
        self.__data: DmlDiagramDataModel = None
        self.__color_transform_definition: DmlDiagramColorTransform = None
        self.__style_definition: DmlDiagramStyleDefinition = None
        self.__enable_cold_rendering_logging: bool = False

    @property
    def alternative_text(self) -> str:
        # WORDSNET-14547 DML diagram object has not non visual shape properties.
        # Non-visual properties moves to graphic frame after grouping shapes.
        return DmlNode.alternative_text.fget(self) if self.dml.is_top_level else ""

    @alternative_text.setter
    def alternative_text(self, value: str) -> None:
        if self.dml.is_top_level:
            DmlNode.alternative_text.fset(self, value)

    @property
    def aspect_ratio_locked(self) -> bool:
        return self.dml.is_top_level and DmlNode.aspect_ratio_locked.fget(self)

    @aspect_ratio_locked.setter
    def aspect_ratio_locked(self, value: bool) -> None:
        if self.dml.is_top_level:
            DmlNode.aspect_ratio_locked.fset(self, value)

    @property
    def color_transform_definition(self) -> DmlDiagramColorTransform:
        return self.__color_transform_definition

    @color_transform_definition.setter
    def color_transform_definition(self, value: DmlDiagramColorTransform) -> None:
        self.__color_transform_definition = value

    @property
    def data(self) -> DmlDiagramDataModel:
        return self.__data

    @data.setter
    def data(self, value: DmlDiagramDataModel) -> None:
        self.__data = value

    @property
    def dml_node_type(self) -> DmlNodeType:
        return DmlNodeType.Diagram

    @property
    def enable_cold_rendering_logging(self) -> bool:
        return self.__enable_cold_rendering_logging

    @enable_cold_rendering_logging.setter
    def enable_cold_rendering_logging(self, value: bool) -> None:
        self.__enable_cold_rendering_logging = value

    @property
    def fill(self) -> DmlFill:
        return self.__data.background.fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__data.background.fill = value

    @property
    def hidden(self) -> bool:
        return self.dml.is_top_level and DmlNode.hidden.fget(self)

    @hidden.setter
    def hidden(self, value: bool) -> None:
        if self.dml.is_top_level:
            DmlNode.hidden.fset(self, value)

    @property
    def layout(self) -> DmlDiagramLayout:
        return self.__layout

    @layout.setter
    def layout(self, value: DmlDiagramLayout) -> None:
        self.__layout = value

    @property
    def name(self) -> str:
        return DmlNode.name.fget(self) if self.dml.is_top_level else ""

    @name.setter
    def name(self, value: str) -> None:
        if self.dml.is_top_level:
            DmlNode.name.fset(self, value)

    @property
    def outline(self) -> DmlOutline:
        return self.__data.whole_formatting.outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.__data.whole_formatting.outline = value

    @property
    def style(self) -> DmlShapeStyle:
        # According to spec ShapeStyle is not supported by DmlDiagram, null is always returned.
        return None

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        # Do nothing.
        pass

    @property
    def style_definition(self) -> DmlDiagramStyleDefinition:
        return self.__style_definition

    @style_definition.setter
    def style_definition(self, value: DmlDiagramStyleDefinition) -> None:
        self.__style_definition = value

    @property
    def title(self) -> str:
        return DmlNode.title.fget(self) if self.dml.is_top_level else ""

    @title.setter
    def title(self, value: str) -> None:
        if self.dml.is_top_level:
            DmlNode.title.fset(self, value)