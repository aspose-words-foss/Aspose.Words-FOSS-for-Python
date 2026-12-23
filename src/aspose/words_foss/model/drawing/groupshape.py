from __future__ import annotations
from typing import overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shapebase import ShapeBase
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.editas import EditAs
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.document.visitoraction import VisitorAction
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    EditAs = _lazy_import(globals(), 'EditAs', 'aspose.words_foss.model.drawing.core.editas', 'EditAs')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')


class GroupShape(ShapeBase):
    @overload
    def __init__(self, doc: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, doc: DocumentBase, markupLanguage: ShapeMarkupLanguage, /) -> None: ...
    def __init__(self, doc: DocumentBase, markupLanguage: ShapeMarkupLanguage = ..., /) -> None:
        if markupLanguage is ...:
            markupLanguage = ShapeMarkupLanguage.Vml
        super().__init__(doc, markupLanguage)
        self.set_shape_type(ShapeType.Group)

    def accept(self, visitor: DocumentVisitor) -> bool:
        return self.accept_core(visitor)

    def accept_end(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_group_shape_end(self)

    def accept_start(self, visitor: DocumentVisitor) -> VisitorAction:
        return visitor.visit_group_shape_start(self)

    def can_insert(self, newChild: Node) -> bool:

        newChildShape = newChild if isinstance(newChild, ShapeBase) else None

        if newChildShape is None:
            return False

        if self.markup_language != newChildShape.markup_language:
            raise ArgumentException(
                "Cannot insert a Shape into a GroupShape with a different markup language"
            )

        if self.markup_language == ShapeMarkupLanguage.Vml:
            return GroupShape.can_insert_base(newChild)

        dml_type = self.dml_node.dml_node_type
        new_dml_type = newChildShape.dml_node.dml_node_type

        if dml_type != DmlNodeType.GraphicFrame and new_dml_type != DmlNodeType.GraphicFrame:
            return GroupShape.can_insert_base(newChild)

        # According to spec graphic frame can be child element of the group or canvas.
        # But actually MSW does not allow insert graphic frame into canvas.
        # Chart can contain graphic frame among user shapes. Although DML chart is initialized
        # as DML node of the Shape type and DML node property has not any restrictions,
        # so for group shape DML node can be assigned with "Chart" type.
        if new_dml_type == DmlNodeType.GraphicFrame:
            return (dml_type == DmlNodeType.WordprocessingGroupShape
                    or dml_type == DmlNodeType.GroupShape
                    or dml_type == DmlNodeType.LockedCanvas
                    or dml_type == DmlNodeType.Chart
                    or dml_type == DmlNodeType.ChartEx)

        # Generally content of the graphic frame expected object which is serialized out as xml.
        return (new_dml_type == DmlNodeType.Chart
                or new_dml_type == DmlNodeType.ChartEx
                or new_dml_type == DmlNodeType.Diagram)

    @staticmethod
    def can_insert_base(newChild: Node) -> bool:

        node_type = newChild.node_type
        if node_type == NodeType.GroupShape or node_type == NodeType.Shape:
            return True
        return False

    @property
    def edit_as(self) -> EditAs:
        return EditAs(self.fetch_shape_attr_internal(shapeattr.EditAs))

    @edit_as.setter
    def edit_as(self, value: EditAs) -> None:
        self.set_shape_attr_internal(shapeattr.EditAs, value)

    @property
    def is_percent_width_inapplicable(self) -> bool:
        return self.is_inline and self.markup_language != ShapeMarkupLanguage.Vml

    @property
    def node_type(self) -> NodeType:
        return NodeType.GroupShape


from inspect import getattr_static as _static

GroupShape.__init__ = _api.keywords(_static(GroupShape, '__init__'), False, [['doc'], ['doc', 'markupLanguage']])
