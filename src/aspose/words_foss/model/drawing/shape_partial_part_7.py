from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.drawing.core.dml.dmlcompositenode import DmlCompositeNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapeadaptor import ShapeAdaptor
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.document.visitoraction import VisitorAction
else:
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    DmlCompositeNode = _lazy_import(globals(), 'DmlCompositeNode', 'aspose.words_foss.model.drawing.core.dml.dmlcompositenode', 'DmlCompositeNode')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    ShapeAdaptor = _lazy_import(globals(), 'ShapeAdaptor', 'aspose.words_foss.model.drawing.shapeadaptor', 'ShapeAdaptor')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')


class Shape_partial_part_7:
    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_shape_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_shape_start(self)

    def can_insert(self, newChild: Node) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        if self.markup_language == ShapeMarkupLanguage.Vml:
            return nodeutil.is_block_level_node(newChild)

        dml_node_type = self.dml_node.dml_node_type

        # Only WordprocessingShape can contain other BlockLevel nodes.
        if dml_node_type == DmlNodeType.WordprocessingShape and nodeutil.is_block_level_node(newChild):
            return True

        if newChild.node_type != NodeType.Shape and newChild.node_type != NodeType.GroupShape:
            return False

        if (not isinstance(self.dml_node, DmlCompositeNode)
                and dml_node_type != DmlNodeType.Chart
                and dml_node_type != DmlNodeType.ChartEx):
            return False

        new_node_type = newChild.dml_node.dml_node_type

        if ((dml_node_type == DmlNodeType.WordprocessingCanvas
             or dml_node_type == DmlNodeType.WordprocessingGroupShape)
                and Shape.can_insert_in_wp_canvas_and_wp_group_shape(new_node_type)):
            return True

        if ((dml_node_type == DmlNodeType.LockedCanvas
             or dml_node_type == DmlNodeType.GroupShape)
                and Shape.can_insert_in_locked_canvas_and_group_shape(new_node_type)):
            return True

        if ((dml_node_type == DmlNodeType.Chart
             or dml_node_type == DmlNodeType.ChartEx)
                and Shape.can_insert_in_chart(new_node_type)):
            return True

        # If current shape has GraphicFrame then it can hold diagram or chart.
        if (dml_node_type == DmlNodeType.GraphicFrame
                and (new_node_type == DmlNodeType.Chart
                     or new_node_type == DmlNodeType.ChartEx
                     or new_node_type == DmlNodeType.Diagram)):
            return True

        # Graphic frame can be inserted into group shape or user shapes of the chart.
        if ((dml_node_type == DmlNodeType.GroupShape
             or dml_node_type == DmlNodeType.WordprocessingGroupShape)
                and new_node_type == DmlNodeType.GraphicFrame):
            return True

        return False

    @staticmethod
    def can_insert_in_chart(dmlNodeType: DmlNodeType) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        return (dmlNodeType == DmlNodeType.Shape
                or dmlNodeType == DmlNodeType.GraphicFrame
                or dmlNodeType == DmlNodeType.ConnectorShape
                or Shape.can_insert_in_composite_shape_exclude_gr_frame(dmlNodeType))

    @staticmethod
    def can_insert_in_composite_shape_exclude_gr_frame(dmlNodeType: DmlNodeType) -> bool:
        # Content of the graphic frame expects object which is serialized out as xml.
        return (dmlNodeType == DmlNodeType.GroupShape
                or dmlNodeType == DmlNodeType.Picture)

    @staticmethod
    def can_insert_in_locked_canvas_and_group_shape(dmlNodeType: DmlNodeType) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        return (dmlNodeType == DmlNodeType.Shape
                or dmlNodeType == DmlNodeType.ConnectorShape
                or dmlNodeType == DmlNodeType.WordprocessingShape
                or Shape.can_insert_in_composite_shape_exclude_gr_frame(dmlNodeType))

    @staticmethod
    def can_insert_in_wp_canvas_and_wp_group_shape(dmlNodeType: DmlNodeType) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        return (dmlNodeType == DmlNodeType.WordprocessingGroupShape
                or dmlNodeType == DmlNodeType.WordprocessingShape
                or Shape.can_insert_in_composite_shape_exclude_gr_frame(dmlNodeType))

    def get_horizontal_margins_i_text_box(self) -> float:
        if self.has_vertical_text_flow():
            # Margins are not used for vertical text flow.
            return 0.0

        shape_adaptor = ShapeAdaptor(self)
        return float(shape_adaptor.margins)

    @property
    def has_smart_art(self) -> bool:
        return self.dml_node is not None and self.dml_node.dml_node_type == DmlNodeType.Diagram

    @property
    def is_percent_width_inapplicable(self) -> bool:
        if self.is_inline:
            return True

        if not self.has_textbox:
            return False

        layout_flow = self.text_box.layout_flow

        return (layout_flow == LayoutFlow.Vertical
                or layout_flow == LayoutFlow.BottomToTop
                or layout_flow == LayoutFlow.TopToBottom
                or layout_flow == LayoutFlow.TopToBottomIdeographic)

    @property
    def node_type(self) -> NodeType:
        return NodeType.Shape