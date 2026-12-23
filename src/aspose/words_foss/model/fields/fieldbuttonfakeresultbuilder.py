from __future__ import annotations
from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.tables.table import Table
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.fields import fieldutil
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.fieldcode.fieldargument import FieldArgument
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    fieldutil = _lazy_import(globals(), 'fieldutil', 'aspose.words_foss.model.fields', 'fieldutil')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class FieldButtonFakeResultBuilder(INodeModifier):
    def __init__(self, fieldParagraph: Paragraph) -> None:
        self.__is_error: bool = False
        self.__document: DocumentBase = fieldParagraph.document
        section = Section(self.__document)
        self.__body: Body = section.append_child(Body(self.__document))
        paragraph = self.__body.append_child(fieldParagraph.clone(False))
        self.__run: Run = paragraph.append_child(Run(self.__document))

    @staticmethod
    def build_field_button_fake_result(displayTextArgument: FieldArgument) -> NodeRange:
        if displayTextArgument is None:
            return None
        builder = FieldButtonFakeResultBuilder(displayTextArgument.field.start.parent_paragraph)
        builder.copy_argument_range(displayTextArgument.range)
        builder.finalize_result()
        return builder.get_result()

    def copy_argument_range(self, range: NodeRange) -> None:
        NodeCopier.copy(range, self.__run, self)
        self.__run.remove()

    def finalize_result(self) -> None:
        if self.__is_error:
            return
        for node in self.__body.get_child_nodes(NodeType.Any, False):
            if self.merge_node(node):
                node.remove()

    def get_result(self) -> NodeRange:
        if self.__is_error:
            run = Run(self.__document, "DisplayText cannot span more than one line!")
            run.font.bold = True
            return NodeRange(run, run)
        paragraph = self.__body.first_paragraph
        return fieldutil.build_field_result_node_range(paragraph, paragraph)

    def is_valid_node(self, node: Node) -> bool:
        if self.__is_error:
            return False
        run = node if isinstance(node, Run) else None
        if run is None:
            return True
        if run.text != controlchar.PageBreak:
            return True
        self.__is_error = True
        return False

    def merge_node(self, node: Node) -> bool:
        if node is self.__body.first_paragraph:
            return False
        node_type = node.node_type
        if node_type == NodeType.Paragraph:
            return self.merge_paragraph(node)
        if node_type == NodeType.Table:
            return self.merge_table(node)
        return False

    def merge_paragraph(self, source: Paragraph) -> bool:
        self.__body.first_paragraph.insert_before(source.first_child, None, None)
        return True

    def merge_table(self, source: Table) -> bool:
        for row in source.rows:
            for cell in row.cells:
                for node in cell.get_child_nodes(NodeType.Any, False):
                    self.merge_node(node)
                self.__body.first_paragraph.append_child(Run(self.__document, controlchar.Cell))
            if not row.is_last_row:
                self.__body.first_paragraph.append_child(Run(self.__document, controlchar.Cell))
        return True

    def modify(self, referenceNode: Node, nodeToModify: Node, modifyChildren: bool, cloningListener: INodeCloningListener) -> Node:
        return self.modify_node(nodeToModify, modifyChildren)

    def modify_node(self, node: Node, modifyChildren: bool) -> Node:
        if not self.is_valid_node(node):
            return None
        node_type = node.node_type
        if node_type == NodeType.Run:
            return self.modify_run(node)
        if node_type == NodeType.Shape:
            return self.modify_shape(node)
        if modifyChildren and node.is_composite:
            composite_node = node
            for child in composite_node.get_child_nodes(NodeType.Any, False):
                if self.modify_node(child, True) is None:
                    child.remove()
        return node

    @staticmethod
    def modify_run(run: Run) -> Node:
        run.text = run.text.replace(controlchar.LineBreak, "")
        return run

    @staticmethod
    def modify_shape(shape: Shape) -> Shape:
        if shape.wrap_type != WrapType.Inline:
            return None
        shape.stroke.visible = False
        shape.fill.visible = False
        shape.get_child_nodes(NodeType.Any, False).clear()
        return shape