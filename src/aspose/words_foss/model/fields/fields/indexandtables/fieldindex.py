from __future__ import annotations
from aspose.words_foss.model.fields.fields.indexandtables.fieldindex_partial_part_1 import FieldIndex_partial_part_1
from aspose.words_foss.model.fields.fields.indexandtables.fieldindex_partial_part_2 import FieldIndex_partial_part_2
from aspose.words_foss.model.fields.fields.indexandtables.fieldindex_partial_part_3 import FieldIndex_partial_part_3

from typing import overload

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.tables.row import Row
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.sections.section import Section
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common.nullableint32 import NullableInt32
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.fieldcode.fieldcodexe import FieldCodeXE
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexwritecontext import FieldIndexWriteContext
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.navigation.inodemodifier import INodeModifier
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')


class FieldIndex(FieldIndex_partial_part_1, FieldIndex_partial_part_2, FieldIndex_partial_part_3, Field, IFieldCodeTokenInfoProvider):
    __write_context: FieldIndexWriteContext = None

    __bookmark_name_switch: str = "\\b"
    __number_of_columns_switch: str = "\\c"
    __sequence_separator_switch: str = "\\d"
    __page_number_separator_switch: str = "\\e"
    __entry_type_switch: str = "\\f"
    __page_range_separator_switch: str = "\\g"
    __heading_switch: str = "\\h"
    __cross_reference_separator_switch: str = "\\k"
    __page_number_list_separator_switch: str = "\\l"
    __letter_range_switch: str = "\\p"
    __run_subentries_on_same_line_switch: str = "\\r"
    __sequence_name_switch: str = "\\s"
    __use_yomi_switch: str = "\\y"
    __language_id_switch: str = "\\z"

    class LinearNodeCopier:
        __separator: str = " "

        def __init__(self, range: NodeRange, compositeModifier: INodeModifier, refNode: Node) -> None:
            document = refNode.document

            run = Run(document)
            paragraph = Paragraph(document)
            body = Body(document)
            section = Section(document)

            section.append_child(body)
            body.append_child(paragraph)
            paragraph.append_child(run)

            self.__paragraph_separator: Run | None = None
            self.__table_row_separator: Run | None = None
            self.__last_table_row: Row | None = None
            self.__last_inline: Node | None = None
            self.__virtual_dom_ref_node: Node = run
            self.__range: NodeRange = range
            self.__composite_modifier: INodeModifier = compositeModifier
            self.__ref_node: Node = refNode
            self.__document: DocumentBase = document

        def append_paragraph_separator(self) -> None:
            if self.__paragraph_separator is None:
                return

            self.append_result_node(self.__paragraph_separator)

            self.__paragraph_separator = None

        def append_result_node(self, node: Node) -> None:
            self.__ref_node.insert_previous(node)

        def append_table_row_separator(self) -> None:
            if self.__table_row_separator is None:
                return

            self.append_result_node(self.__table_row_separator)

            self.__last_table_row = None
            self.__table_row_separator = None

        @overload
        @staticmethod
        def copy(range: NodeRange, compositeModifier: INodeModifier, refNode: Node, /) -> None: ...
        @overload
        @staticmethod
        def copy(self) -> None: ...
        @staticmethod
        def copy(range: NodeRange = ..., compositeModifier: INodeModifier = ..., refNode: Node = ..., /) -> None:
            copier = FieldIndex.LinearNodeCopier(range, compositeModifier, refNode)
            copier.__copy_nodes()

        def __copy_nodes(self) -> None:
            result = NodeCopier.copy_without_fields(
                self.__range,
                self.__virtual_dom_ref_node,
                self.__composite_modifier,
                None,
                True,
                NodeCopierOptions.UseSourceStartAncestorPr
                | NodeCopierOptions.SkipCrossStructureAnnotations
                | NodeCopierOptions.CloneNode,
            )

            if result is None:
                return

            for node in result:
                if self.need_skip_node(node):
                    continue

                node_type = node.node_type
                if node_type == NodeType.Paragraph:
                    self.visit_paragraph(node)
                elif node_type == NodeType.Row:
                    self.visit_table_row(node)
                elif isinstance(node, IInline):
                    self.visit_inline(node)

        def need_skip_node(self, node: Node) -> bool:
            if self.__last_inline is None:
                return False

            if not node.is_ancestor_node(self.__last_inline):
                return False

            return True

        def visit_inline(self, node: Node) -> None:
            self.__last_inline = node
            self.append_result_node(node.clone(True))

        def visit_paragraph(self, paragraph: Paragraph) -> None:
            if self.__last_table_row is not None and paragraph.parent_row is not self.__last_table_row:
                self.append_table_row_separator()

            self.append_paragraph_separator()

            self.__paragraph_separator = Run(
                self.__document,
                self.__separator,
                paragraph.paragraph_break_run_pr,
            )

        def visit_table_row(self, row: Row) -> None:
            self.append_paragraph_separator()
            self.append_table_row_separator()

            self.__table_row_separator = Run(self.__document, self.__separator)
            self.__last_table_row = row

    @property
    def bookmark_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__bookmark_name_switch)

    @bookmark_name.setter
    def bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__bookmark_name_switch, value)

    @property
    def cross_reference_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__cross_reference_separator_switch)

    @cross_reference_separator.setter
    def cross_reference_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__cross_reference_separator_switch, value)

    @property
    def entry_type(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__entry_type_switch)

    @entry_type.setter
    def entry_type(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__entry_type_switch, value)

    @staticmethod
    def has_body_as_story_ancestor(node: Node) -> bool:
        return node.get_story_ancestor(NodeType.Body) is not None

    @property
    def has_number_of_columns_switch(self) -> bool:
        return self.field_code_cache.has_switch(self.__number_of_columns_switch)

    @property
    def has_page_number_separator(self) -> bool:
        return self.field_code_cache.has_switch(self.__page_number_separator_switch)

    @property
    def has_sequence_name(self) -> bool:
        return self.field_code_cache.has_switch(self.__sequence_name_switch)

    @property
    def heading(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__heading_switch)

    @heading.setter
    def heading(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__heading_switch, value)

    @property
    def language_id(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__language_id_switch)

    @language_id.setter
    def language_id(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__language_id_switch, value)

    @property
    def letter_range(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__letter_range_switch)

    @letter_range.setter
    def letter_range(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__letter_range_switch, value)

    @staticmethod
    def need_invert_bold(fieldCodeXE: FieldCodeXE) -> bool:
        return fieldCodeXE is not None and fieldCodeXE.is_bold

    @staticmethod
    def need_invert_italic(fieldCodeXE: FieldCodeXE) -> bool:
        return fieldCodeXE is not None and fieldCodeXE.is_italic

    @property
    def number_of_columns(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__number_of_columns_switch)

    @number_of_columns.setter
    def number_of_columns(self, value: str) -> None:
        self.field_code_cache.set_switch_as_int_32(self.__number_of_columns_switch, value)

    @property
    def number_of_columns_as_int_32(self) -> NullableInt32:
        return self.field_code_cache.get_switch_argument_as_int_32(self.__number_of_columns_switch)

    @property
    def page_number_list_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_number_list_separator_switch)

    @page_number_list_separator.setter
    def page_number_list_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_number_list_separator_switch, value)

    @property
    def page_number_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_number_separator_switch)

    @page_number_separator.setter
    def page_number_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_number_separator_switch, value)

    @property
    def page_range_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_range_separator_switch)

    @page_range_separator.setter
    def page_range_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_range_separator_switch, value)

    @property
    def run_subentries_on_same_line(self) -> bool:
        return self.field_code_cache.has_switch(self.__run_subentries_on_same_line_switch)

    @run_subentries_on_same_line.setter
    def run_subentries_on_same_line(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__run_subentries_on_same_line_switch, value)

    @property
    def sequence_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__sequence_name_switch)

    @sequence_name.setter
    def sequence_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__sequence_name_switch, value)

    @property
    def sequence_separator(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__sequence_separator_switch)

    @sequence_separator.setter
    def sequence_separator(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__sequence_separator_switch, value)

    @property
    def use_yomi(self) -> bool:
        return self.field_code_cache.has_switch(self.__use_yomi_switch)

    @use_yomi.setter
    def use_yomi(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__use_yomi_switch, value)