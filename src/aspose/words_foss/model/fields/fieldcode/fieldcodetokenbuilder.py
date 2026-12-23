from __future__ import annotations

from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.fieldcode.fieldcodetoken import FieldCodeToken
    from aspose.words_foss.model.fields.fieldcode.ifieldcodetokenizer import IFieldCodeTokenizer
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
    from aspose.words_foss.model.text.runpr import RunPr
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    DocumentPosition = _lazy_import(globals(), 'DocumentPosition', 'aspose.words_foss.model.nodes.navigation.documentposition', 'DocumentPosition')
    FieldCodeToken = _lazy_import(globals(), 'FieldCodeToken', 'aspose.words_foss.model.fields.fieldcode.fieldcodetoken', 'FieldCodeToken')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class FieldCodeTokenBuilder:
    def __init__(self) -> None:
        self.__builder: StringBuilder | None = None
        self.__rich_builder: RichStringBuilder | None = None
        self.__complete_field_start_position: DocumentPosition = DocumentPosition.Void
        self.__complete_field_end_position: DocumentPosition = DocumentPosition.Void
        self.__start_position: DocumentPosition = DocumentPosition.Void
        self.__end_position: DocumentPosition = DocumentPosition.Void

    def append_char(self, c: str, runPr: RunPr) -> None:
        self.builder.append(c)

        if runPr is None:
            runPr = RunPr()

        self.rich_builder.append(c, runPr)

    def append_token(self, tokenizer: IFieldCodeTokenizer) -> None:
        if not self.has_content:
            self.start_position = tokenizer.get_current_position()

        if tokenizer.current_token == FieldCodeToken.TextChar:
            self.builder.append(tokenizer.current_char)

            self.rich_builder.append(
                tokenizer.current_char,
                self.resolve_run_formatting(tokenizer.current_node),
            )

    @property
    def builder(self) -> StringBuilder:
        if self.__builder is None:
            self.__builder = StringBuilder()
        return self.__builder

    def clear(self) -> None:
        if self.__builder is not None:
            self.__builder.length = 0
            self.rich_builder.clear()

        self.start_position = DocumentPosition.Void
        self.end_position = DocumentPosition.Void

        self.__complete_field_start_position = DocumentPosition.Void
        self.__complete_field_end_position = DocumentPosition.Void

    @property
    def end_position(self) -> DocumentPosition:
        return self.__end_position

    @end_position.setter
    def end_position(self, value: DocumentPosition) -> None:
        self.__end_position = value

    def finalize_token(self, tokenizer: IFieldCodeTokenizer) -> None:
        if not self.start_position.is_void:
            self.end_position = tokenizer.get_current_position()

        if (not self.__complete_field_start_position.is_void
                and tokenizer.current_token == FieldCodeToken.ChildFieldEnd):
            self.__complete_field_end_position = DocumentPosition.create_position_after(
                tokenizer.current_node
            )

    def get_complete_field_node_range(self) -> NodeRange:
        return NodeRange(self.__complete_field_start_position, self.__complete_field_end_position)

    def get_node_range(self) -> NodeRange:
        return NodeRange(self.start_position, self.end_position)

    @property
    def has_content(self) -> bool:
        if self.length > 0:
            return True

        return (not self.start_position.is_void) or (not self.end_position.is_void)

    @property
    def length(self) -> int:
        if self.__builder is not None:
            return self.__builder.length
        return 0

    def merge_with(self, builder: FieldCodeTokenBuilder) -> None:
        if not builder.has_content:
            return

        if not self.has_content:
            self.start_position = builder.start_position

        self.end_position = builder.end_position

        self.builder.append(builder.text)

        rich_text = builder.rich_text
        for i in range(rich_text.length):
            self.rich_builder.append_internal(rich_text.get_internal(i))

        builder.clear()

    @staticmethod
    def resolve_run_formatting(node: Node) -> RunPr:
        run = node if isinstance(node, Run) else None
        return run.run_pr if run is not None else RunPr()

    @property
    def rich_builder(self) -> RichStringBuilder:
        if self.__rich_builder is None:
            self.__rich_builder = RichStringBuilder()
        return self.__rich_builder

    @property
    def rich_text(self) -> RichString:
        if self.__rich_builder is not None:
            return self.__rich_builder.to_rich_string()
        return RichString.Empty

    @property
    def start_position(self) -> DocumentPosition:
        return self.__start_position

    @start_position.setter
    def start_position(self, value: DocumentPosition) -> None:
        self.__start_position = value

    @property
    def text(self) -> str:
        if self.__builder is not None:
            return self.__builder.to_string()
        return ""

    def visit_field_start(self, tokenizer: IFieldCodeTokenizer) -> None:
        if self.start_position.is_void:
            self.__complete_field_start_position = DocumentPosition.create_position_before(
                tokenizer.current_node
            )