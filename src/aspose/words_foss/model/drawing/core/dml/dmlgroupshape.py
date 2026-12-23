from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.dmlcompositenode import DmlCompositeNode
from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline


class DmlGroupShape(DmlCompositeNode, IDmlCommonShapePrSource):

    def __init__(self, groupShapeType: DmlNodeType) -> None:
        super().__init__()
        self.__outline: 'DmlOutline' = None
        self.__style: DmlShapeStyle = None
        self.__text_shape: DmlTextShape = None
        self.__group_shape_type: DmlNodeType = None
        self.__dml_bw_mode: BWMode = BWMode(255)

        if (groupShapeType != DmlNodeType.GroupShape
                and groupShapeType != DmlNodeType.WordprocessingGroupShape
                and groupShapeType != DmlNodeType.SpTree
                and groupShapeType != DmlNodeType.GraphicFrame):
            raise ArgumentException("Unexpected group shape type.")

        self.__group_shape_type = groupShapeType

    @property
    def bw_mode(self) -> BWMode:
        return self.__dml_bw_mode

    @bw_mode.setter
    def bw_mode(self, value: BWMode) -> None:
        self.__dml_bw_mode = value

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        lhs = super().clone(isCloneChildren, cloningListener)

        if self.__text_shape is not None:
            lhs.__text_shape = self.__text_shape.clone()

        return lhs

    @property
    def dml_node_type(self) -> DmlNodeType:
        return self.__group_shape_type

    def has_parent_locked_canvas(self, node: 'DmlGroupShape') -> bool:
        parent = node.parent
        if parent is None or parent.node_type != NodeType.GroupShape:
            return False

        parent_dml_node = parent.dml_node
        if parent_dml_node is None:
            return False

        if parent_dml_node.dml_node_type == DmlNodeType.LockedCanvas:
            return True

        if parent_dml_node.dml_node_type == DmlNodeType.GroupShape:
            return self.has_parent_locked_canvas(parent_dml_node)

        return False

    @property
    def is_parent_locked_canvas(self) -> bool:
        return self.has_parent_locked_canvas(self)

    @property
    def outline(self) -> 'DmlOutline':
        return self.__outline

    @outline.setter
    def outline(self, value: 'DmlOutline') -> None:
        self.__outline = value

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value

    @property
    def text_shape(self) -> DmlTextShape:
        return self.__text_shape

    @text_shape.setter
    def text_shape(self, value: DmlTextShape) -> None:
        self.__text_shape = value