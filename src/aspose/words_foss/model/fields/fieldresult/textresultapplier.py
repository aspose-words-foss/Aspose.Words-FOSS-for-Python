from __future__ import annotations

from typing import overload

from aspose.words_foss.model.fields.fieldresult.fieldresultapplier import FieldResultApplier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.fieldformattingresult import FieldFormattingResult
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodeutil import is_non_whitespace
    from aspose.words_foss.model.document.paragraphbreakcharreplacement import ParagraphBreakCharReplacement
    from aspose.words_foss.model.fields.fieldcode.strings.richstring import RichString
else:
    DocumentBuilder = _lazy_import(globals(), 'DocumentBuilder', 'aspose.words_foss.model.document.documentbuilder', 'DocumentBuilder')
    FieldFormattingResult = _lazy_import(globals(), 'FieldFormattingResult', 'aspose.words_foss.model.fields.format.fieldformattingresult', 'FieldFormattingResult')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    is_non_whitespace = _lazy_import(globals(), 'is_non_whitespace', 'aspose.words_foss.model.nodes.nodeutil', 'is_non_whitespace')
    ParagraphBreakCharReplacement = _lazy_import(globals(), 'ParagraphBreakCharReplacement', 'aspose.words_foss.model.document.paragraphbreakcharreplacement', 'ParagraphBreakCharReplacement')
    RichString = _lazy_import(globals(), 'RichString', 'aspose.words_foss.model.fields.fieldcode.strings.richstring', 'RichString')


class TextResultApplier(FieldResultApplier):
    @overload
    def __init__(self, field: Field, result: str, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: str, applyFormat: bool, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: FieldFormattingResult, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: FieldFormattingResult, paragraphBreakCharReplacement: ParagraphBreakCharReplacement, /) -> None: ...
    @overload
    def __init__(self, field: Field, result: FieldFormattingResult, applyFormat: bool, /) -> None: ...
    def __init__(self, field: Field, result: str | FieldFormattingResult, applyFormat: bool | ParagraphBreakCharReplacement = ..., /) -> None:
        replacement = None
        if isinstance(result, str):
            # (field, string) -> this(field, string, true)
            # (field, string, applyFormat) -> this(field, new FieldFormattingResult(...), applyFormat)
            apply_format = True if applyFormat is Ellipsis else applyFormat
            result = FieldFormattingResult(RichString.create_from_string(result), False)
        else:
            if applyFormat is Ellipsis:
                apply_format = True
            elif isinstance(applyFormat, ParagraphBreakCharReplacement):
                apply_format = True
                replacement = applyFormat
            else:
                apply_format = applyFormat

        super().__init__(field, apply_format)
        self.__result = result
        if replacement is None:
            self.__paragraph_break_char_replacement = ParagraphBreakCharReplacement(0)
        else:
            self.__paragraph_break_char_replacement = replacement

    def apply_result_core(self) -> None:
        document = self.field.fetch_document()
        # Use the builder because it inserts multi-paragraph text properly.
        builder = DocumentBuilder(document)
        builder.paragraph_break_char_replacement = self.__paragraph_break_char_replacement

        # WORDSNET-4921 Set font attributes from the previous node.
        # WORDSNET-13345 Set font attributes from field code node.
        self.move_and_set_font_attributes_from_previous_node(builder, self.field.end, self.field.start)

        FieldTextHelper.write_text_bidi_aware(self.field, builder, self.__result)

    def is_hidden(self, inline: Inline) -> bool:
        if self.field.is_updating:
            return self.field.updater.hidden_attribute_cache.get_hidden_attribute(inline)
        return inline.is_hidden_or_deleted

    def move_and_set_font_attributes_from_previous_node(self, builder: DocumentBuilder, refNode: Node, formattingStartpointNode: FieldStart) -> None:
        builder.move_to(refNode)

        isStartHidden = self.is_hidden(formattingStartpointNode)

        # Originally, the inserted text should get the attributes from the first non whitespace node.
        # Later they may or may not be revised when applying the field format.
        # DocumentBuilder.MoveTo() sets the attributes from the next node.
        # So look for a following inline node to get the formatting attributes from.
        formattingSource = formattingStartpointNode
        inlineFormattingSource = None
        while True:
            formattingSource = formattingSource.next_sibling
            inlineFormattingSource = formattingSource if isinstance(formattingSource, Inline) else None
            if (inlineFormattingSource is not None
                    and is_non_whitespace(inlineFormattingSource)
                    and (self.is_hidden(inlineFormattingSource) == isStartHidden)):
                break
            if formattingSource is None:
                break

        if inlineFormattingSource is not None:
            # Use the attributes from the previous node, if they are present.
            builder.set_font(inlineFormattingSource.run_pr, True)
        # Do not change the attributes if a valid previous node not found.
        # They are still set from the refNode by DocumentBuilder.MoveTo().