from __future__ import annotations
from typing import overload

from aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier import FieldTokenDecoderNodeModifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.nodes import nodeutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
    from aspose.words_foss.model.text.inlinestory import InlineStory
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldcode.strings.richchar import RichChar
    from aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder import RichStringBuilder
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')
    InlineStory = _lazy_import(globals(), 'InlineStory', 'aspose.words_foss.model.text.inlinestory', 'InlineStory')
    RichStringBuilder = _lazy_import(globals(), 'RichStringBuilder', 'aspose.words_foss.model.fields.fieldcode.strings.richstringbuilder', 'RichStringBuilder')


class FieldXETextArgumentDecoderNodeModifier(FieldTokenDecoderNodeModifier):
    def __init__(self, textRange: NodeRange) -> None:
        super().__init__(textRange, FieldTokenDecoderOptions.All)

    def prepare_modify(self, referenceNode: Node, nodeToModify: Node) -> bool:
        if nodeutil.is_zln(nodeToModify) or isinstance(nodeToModify, InlineStory):
            return False

        return True

    @overload
    def process_decoded_token_char(self, builder: StringBuilder, c: str, positionInTokenPart: int, /) -> StringBuilder: ...
    @overload
    def process_decoded_token_char(self, builder: RichStringBuilder, c: RichChar, positionInTokenPart: int, /) -> RichStringBuilder: ...
    def process_decoded_token_char(self, builder: StringBuilder | RichStringBuilder, c: str | RichChar, positionInTokenPart: int, /) -> StringBuilder | RichStringBuilder:
        if isinstance(builder, RichStringBuilder):
            return super().process_decoded_token_char(builder, c, positionInTokenPart)

        # Replace any whitespace character by the space as MS Word does.
        # C# char.IsWhiteSpace does not count U+001C to U+001F, which Python's isspace() does.
        modified_char = (
            controlchar.SpaceChar
            if c.isspace() and c not in "\x1c\x1d\x1e\x1f"
            else c
        )
        return super().process_decoded_token_char(builder, modified_char, positionInTokenPart)