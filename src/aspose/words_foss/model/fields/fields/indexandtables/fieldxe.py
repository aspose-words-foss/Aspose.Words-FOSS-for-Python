from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.fields.fieldcode.fieldcodexe import FieldCodeXE
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentry import IndexEntry
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.numbering.numberconverter import number_to_string
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    IndexEntry = _lazy_import(globals(), 'IndexEntry', 'aspose.words_foss.model.fields.fields.indexandtables.index.indexentry', 'IndexEntry')
    number_to_string = _lazy_import(globals(), 'number_to_string', 'aspose.words_foss.model.numbering.numberconverter', 'number_to_string')


class FieldXE(Field, IFieldCodeTokenInfoProvider):
    TextArgumentIndex: int = 0
    __is_bold_switch: str = "\\b"
    __entry_type_switch: str = "\\f"
    __is_italic_switch: str = "\\i"
    __page_range_bookmark_name_switch: str = "\\r"
    __page_number_replacement_switch: str = "\\t"
    __yomi_switch: str = "\\y"

    @property
    def entry_type(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__entry_type_switch)

    @entry_type.setter
    def entry_type(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__entry_type_switch, value)

    def format_page_number(self, pageNumber: int) -> str:
        format_section = self.start.get_ancestor(NodeType.Section)
        return number_to_string(pageNumber, format_section.page_setup.page_number_style, False)

    @staticmethod
    def get_story_ancestor_type(node: Node) -> NodeType:
        return node.get_story_ancestor(NodeType.Any).node_type

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (self.__is_bold_switch, self.__is_italic_switch):
            return FieldSwitchType.Flag
        if switchName in (
            self.__entry_type_switch,
            self.__page_range_bookmark_name_switch,
            self.__page_number_replacement_switch,
            self.__yomi_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @staticmethod
    def has_valid_text(fieldCode: FieldCodeXE) -> bool:
        # Entries with an empty or whitespace text should not be processed.
        text = fieldCode.text
        if text is None:
            return False

        index = stringutil.index_of_non_whitespace(text)
        if index == -1:
            return False

        # Entries with empty subentries of the min level should not be processed.
        return text[index] != IndexEntry.SubentrySeparator

    @property
    def is_bold(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_bold_switch)

    @is_bold.setter
    def is_bold(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_bold_switch, value)

    @property
    def is_italic(self) -> bool:
        return self.field_code_cache.has_switch(self.__is_italic_switch)

    @is_italic.setter
    def is_italic(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__is_italic_switch, value)

    def is_valid(self) -> bool:
        node = self.start
        while True:
            node = node.get_story_ancestor(NodeType.Any)
            if node is None:
                return False

            node_type = node.node_type
            if node_type in (NodeType.Shape, NodeType.GroupShape):
                # Index entries in shapes are accessed if they are inside bodies.
                # So get the next one story ancestor.
                continue
            if node_type == NodeType.Document:
                # Index entries inside bodies are accessed.
                return True
            # Index entries inside headers, footers, comments or footnotes are not accessed.
            return False

    @property
    def page_number_replacement(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_number_replacement_switch)

    @page_number_replacement.setter
    def page_number_replacement(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_number_replacement_switch, value)

    @property
    def page_number_replacement_range(self) -> NodeRange:
        return self.field_code_cache.get_switch_argument_range(self.__page_number_replacement_switch)

    @property
    def page_range_bookmark_name(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_range_bookmark_name_switch)

    @page_range_bookmark_name.setter
    def page_range_bookmark_name(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_range_bookmark_name_switch, value)

    def should_be_processed(self, fieldCode: FieldCodeXE) -> bool:
        return self.is_valid() and self.has_valid_text(fieldCode)

    @property
    def text(self) -> str:
        return self.field_code_cache.get_argument_as_string(self.TextArgumentIndex)

    @text.setter
    def text(self, value: str) -> None:
        self.field_code_cache.set_argument(self.TextArgumentIndex, value)

    @property
    def text_range(self) -> NodeRange:
        return self.field_code_cache.get_argument_range(self.TextArgumentIndex)

    @property
    def yomi(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__yomi_switch)

    @yomi.setter
    def yomi(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__yomi_switch, value)