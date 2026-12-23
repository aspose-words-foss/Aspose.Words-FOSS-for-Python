from __future__ import annotations
import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.dmlcompositenode import DmlCompositeNode
from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline


class DmlLockedCanvas(DmlCompositeNode, IDmlCommonShapePrSource):
    def __init__(self, canvasType: DmlNodeType) -> None:
        super().__init__()
        self.__outline: "DmlOutline" = None
        self.__style: DmlShapeStyle = None
        if canvasType != DmlNodeType.LockedCanvas and canvasType != DmlNodeType.WordprocessingCanvas:
            raise ArgumentException("Unexpected canvas type")
        self.__canvas_type: DmlNodeType = canvasType

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        return copy.copy(self)

    @property
    def dml_node_type(self) -> DmlNodeType:
        return self.__canvas_type

    @property
    def outline(self) -> "DmlOutline":
        return self.__outline

    @outline.setter
    def outline(self, value: "DmlOutline") -> None:
        self.__outline = value

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value