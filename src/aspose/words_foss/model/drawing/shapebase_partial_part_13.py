from __future__ import annotations

from typing import TYPE_CHECKING, overload

from dotnet.drawing import Color
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.drawing.core.locks import Locks
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.runpr import RunPr


class ShapeBase_partial_part_13:
    @overload
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener, /) -> Node: ...
    @overload
    def clone(self, isCloneChildren: bool, /) -> Node: ...
    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener = ..., /) -> Node:
        from aspose.words_foss.model.nodes.compositenode import CompositeNode
        if cloningListener is ...:
            return CompositeNode.clone(self, isCloneChildren)
        from aspose.words_foss.model.formatting import attrcollectionextension

        lhs = CompositeNode.clone(self, isCloneChildren, cloningListener)
        lhs._ShapeBase__shape_pr = attrcollectionextension.clone(self._ShapeBase__shape_pr)
        lhs._ShapeBase__run_pr = attrcollectionextension.clone(self._ShapeBase__run_pr)
        lhs._ShapeBase__locks_cache = None
        lhs._ShapeBase__font_cache = None
        lhs._ShapeBase__graphic_data = None
        if self.dml_node is not None:
            lhs.dml_node = self.dml_node.clone(isCloneChildren, cloningListener)
            lhs.dml_node.set_drawing_ml(lhs)
        return lhs

    @property
    def document_i_inline(self) -> DocumentBase:
        return self.document

    @property
    def font(self) -> Font:
        from aspose.words_foss.model.text.font import Font

        if self._ShapeBase__font_cache is None:
            self._ShapeBase__font_cache = Font(self, self.document)
        return self._ShapeBase__font_cache

    def get_expanded_run_pr(self, flags: RunPrExpandFlags) -> RunPr:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.get_expanded_run_pr(self, flags)

    def get_expanded_run_pr_i_inline(self, flags: RunPrExpandFlags) -> RunPr:
        from aspose.words_foss.model.text import inlinehelper

        return inlinehelper.get_expanded_run_pr(self, flags)

    def has_bookmarks(self) -> bool:
        return self.get_child_nodes(NodeType.BookmarkStart, True).count > 0

    def has_dml_nodes(self, dmlNodeType: DmlNodeType) -> bool:
        if self.dml_node is not None and self.dml_node.dml_node_type == dmlNodeType:
            return True

        child_shapes = self.get_child_nodes(NodeType.Shape, True).to_array()
        for child_node in child_shapes:
            child_shape = child_node  # casting for java
            if child_shape.dml_node is not None and child_shape.dml_node.dml_node_type == dmlNodeType:
                return True

        return False

    def has_fields(self) -> bool:
        return self.get_child_nodes(NodeType.FieldStart, True).count > 0

    def has_h_refs(self) -> bool:
        if self.node_type == NodeType.Shape:
            return bool(self.h_ref)

        for child_shape in self.get_child_nodes(NodeType.Shape, True):
            if self.h_ref:
                return True

        return False

    def has_images(self) -> bool:
        for child_shape in self.get_child_nodes(NodeType.Shape, True):
            if child_shape.has_image:
                return True

        return False

    def has_non_empty_textbox(self) -> bool:
        from aspose.foundation.base import stringutil

        if not self.has_textbox:
            return False

        return not stringutil.contains_only_whitespaces(self.get_text()) or self.has_images()

    def has_text_boxes(self) -> bool:
        if self.node_type == NodeType.Shape:
            return self.has_child_nodes

        for child_shape in self.get_child_nodes(NodeType.Shape, True):
            if child_shape.has_child_nodes:
                return True

        return False

    @property
    def has_textbox(self) -> bool:
        if (self._ShapeBase__textbox_id > 0) or (self._ShapeBase__linked_textbox_id > 0):
            return True

        child = self.first_non_annotation_child
        return (child is not None) and (child.node_level == NodeLevel.Block)

    @property
    def is_in_locked_canvas(self) -> bool:
        top_shape = self.get_top_level_parent_shape()
        return (top_shape.dml_node is not None) and (
            top_shape.dml_node.dml_node_type == DmlNodeType.LockedCanvas
        )

    @property
    def linked_textbox_id(self) -> int:
        return self._ShapeBase__linked_textbox_id

    @linked_textbox_id.setter
    def linked_textbox_id(self, value: int) -> None:
        self._ShapeBase__linked_textbox_id = value

    @property
    def locks(self) -> Locks:
        from aspose.words_foss.model.drawing.core.locks import Locks

        if self._ShapeBase__locks_cache is None:
            self._ShapeBase__locks_cache = Locks(self)
        return self._ShapeBase__locks_cache

    def remove_shadow(self) -> None:
        self.graphic_data.remove_shadow()

    @property
    def shadow_colors(self) -> Color:
        return self.graphic_data.shadow_color

    @shadow_colors.setter
    def shadow_colors(self, value: Color) -> None:
        self.graphic_data.shadow_color = value

    @property
    def shadow_type(self) -> ShadowType:
        return self.graphic_data.shadow_type

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        self.graphic_data.remove_shadow()
        self.graphic_data.shadow_type = value

    @property
    def support_rendering(self) -> bool:
        from aspose.words_foss.model.drawing.shape import Shape

        if self.markup_language == ShapeMarkupLanguage.Dml and self.node_type == NodeType.Shape:
            from aspose.foundation.images import imageutil

            image_data = Shape.image_data.fget(self)  # ((Shape)this).ImageData
            if image_data.has_image_bytes:
                return not imageutil.is_mov(image_data.image_bytes)

        return True

    @property
    def textbox_id(self) -> int:
        return self._ShapeBase__textbox_id

    @textbox_id.setter
    def textbox_id(self, value: int) -> None:
        self._ShapeBase__textbox_id = value

    @property
    def visible(self) -> bool:
        return self.graphic_data.shadow_enabled


from inspect import getattr_static as _static

ShapeBase_partial_part_13.clone = _api.keywords(_static(ShapeBase_partial_part_13, 'clone'), False, [['isCloneChildren', 'cloningListener'], ['isCloneChildren']])
