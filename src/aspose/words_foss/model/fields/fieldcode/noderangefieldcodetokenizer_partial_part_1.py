from __future__ import annotations

from typing import TYPE_CHECKING


from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.fieldcode.fieldcodetoken import FieldCodeToken
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldCodeToken = _lazy_import(globals(), 'FieldCodeToken', 'aspose.words_foss.model.fields.fieldcode.fieldcodetoken', 'FieldCodeToken')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition
    from aspose.words_foss.model.fields.field import Field


class NodeRangeFieldCodeTokenizer_partial_part_1:
    @property
    def current_bidi(self) -> bool:
        from aspose.words_foss.model.text.inline import Inline

        current_inline_node = self.current_node
        # Return Bidi attribute of the current Inline node if it is defined.
        return isinstance(current_inline_node, Inline) and bool(current_inline_node.font.bidi)

    @property
    def current_char(self) -> str:
        return self.current_node.text[self.current_document_position.offset]

    @property
    def current_document_position(self) -> DocumentPosition:
        return self._NodeRangeFieldCodeTokenizer__node_enumerator.current_position

    @property
    def current_font_name(self) -> str:
        from aspose.words_foss.model.text.inline import Inline

        current_inline_node = self.current_node
        if isinstance(current_inline_node, Inline):
            return current_inline_node.font.name
        return None

    @property
    def current_locale_id(self) -> int:
        from aspose.words_foss.model.text.inline import Inline
        from aspose.words_foss.model.text.runpr import RunPr

        current_inline_node = self.current_node
        # Return LocaleId attribute of the current Inline node if it is defined.
        if isinstance(current_inline_node, Inline):
            return current_inline_node.font.locale_id
        return RunPr.ProcessOrUserDefaultLanguageId

    @property
    def current_locale_id_bi(self) -> int:
        from aspose.words_foss.model.text.inline import Inline
        from aspose.words_foss.model.text.runpr import RunPr

        current_inline_node = self.current_node
        # Return LocaleIdBi attribute of the current Inline node if it is defined.
        if isinstance(current_inline_node, Inline):
            return current_inline_node.font.locale_id_bi
        return RunPr.ProcessOrUserDefaultLanguageId

    @property
    def current_locale_id_far_east(self) -> int:
        from aspose.words_foss.model.text.inline import Inline
        from aspose.words_foss.model.text.runpr import RunPr

        current_inline_node = self.current_node
        # Return LocaleIdFarEast attribute of the current Inline node if it is defined.
        if isinstance(current_inline_node, Inline):
            return current_inline_node.font.locale_id_far_east
        return RunPr.ProcessOrUserDefaultLanguageId

    def dispose(self) -> None:
        node_enumerator = self._NodeRangeFieldCodeTokenizer__node_enumerator
        if node_enumerator is not None:
            node_enumerator.dispose()

    @staticmethod
    def get_code_as_string(field: Field) -> str:
        from aspose.words_foss.model.fields.fieldcode.noderangefieldcodetokenizer import NodeRangeFieldCodeTokenizer

        builder = StringBuilder()
        tokenizer = NodeRangeFieldCodeTokenizer(field)
        try:
            while tokenizer.move_to_next_token():
                token = tokenizer.current_token
                if token == FieldCodeToken.TextChar:
                    if not tokenizer.is_end_of_token:
                        builder.append(tokenizer.current_char)
                elif token in (
                    FieldCodeToken.Paragraph,
                    FieldCodeToken.Section,
                    FieldCodeToken.NonTextNode,
                    FieldCodeToken.ChildFieldStart,
                    FieldCodeToken.ChildFieldSeparator,
                    FieldCodeToken.ChildFieldEnd,
                ):
                    # Skip these.
                    pass
                else:
                    raise ArgumentOutOfRangeException()
        finally:
            tokenizer.dispose()

        return builder.to_string()

    def get_current_position(self) -> DocumentPosition:
        from aspose.words_foss.model.nodes.navigation.documentposition import DocumentPosition

        token = self.current_token
        if token == FieldCodeToken.ChildFieldSeparator:
            return DocumentPosition.create_position_after(self.current_node)
        if token == FieldCodeToken.ChildFieldStart or token == FieldCodeToken.ChildFieldEnd:
            return DocumentPosition.create_position_before(self.current_node)

        current_node = self.current_node
        if not current_node.is_composite or current_node.node_type == NodeType.Shape:
            return self.current_document_position.clone()
        else:
            if self.current_document_position.is_start:
                return current_node.get_before_document_position()
            return current_node.get_after_document_position()

    @property
    def is_end_of_token(self) -> bool:
        return self.current_document_position.is_end