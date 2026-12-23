from __future__ import annotations
from aspose.words_foss.model.fields.fieldresult.fieldresultapplier import FieldResultApplier
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.update.commentidsregeneratornodemodifier import CommentIdsRegeneratorNodeModifier
    from aspose.words_foss.model.nodes.navigation.compositemodifier import CompositeModifier
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier import FieldTokenDecoderNodeModifier
    from aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions import FieldTokenDecoderOptions
    from aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.fieldtokendecoderoptionsutil import with_escape_chars
    from aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.fieldtokendecoderoptionsutil import with_trim_double_quotes
    from aspose.words_foss.model.fields.fieldutil import preserve_double_quotes_in_result
    from aspose.words_foss.model.fields.fieldutil import preserve_escaping_backslashes_in_result
    from aspose.words_foss.model.nodes.manipulation.nodecopier import NodeCopier
    from aspose.words_foss.model.nodes.manipulation.nodecopieroptions import NodeCopierOptions
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    CommentIdsRegeneratorNodeModifier = _lazy_import(globals(), 'CommentIdsRegeneratorNodeModifier', 'aspose.words_foss.model.fields.update.commentidsregeneratornodemodifier', 'CommentIdsRegeneratorNodeModifier')
    CompositeModifier = _lazy_import(globals(), 'CompositeModifier', 'aspose.words_foss.model.nodes.navigation.compositemodifier', 'CompositeModifier')
    FieldTokenDecoderNodeModifier = _lazy_import(globals(), 'FieldTokenDecoderNodeModifier', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecodernodemodifier', 'FieldTokenDecoderNodeModifier')
    FieldTokenDecoderOptions = _lazy_import(globals(), 'FieldTokenDecoderOptions', 'aspose.words_foss.model.fields.fieldcode.fieldtokendecoderoptions', 'FieldTokenDecoderOptions')
    with_escape_chars = _lazy_import(globals(), 'with_escape_chars', 'aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.fieldtokendecoderoptionsutil', 'with_escape_chars')
    with_trim_double_quotes = _lazy_import(globals(), 'with_trim_double_quotes', 'aspose.words_foss.generated.aspose_enumextensionsgenerator.aspose_enumextensionsgenerator_enumextensionsgenerator.fieldtokendecoderoptionsutil', 'with_trim_double_quotes')
    preserve_double_quotes_in_result = _lazy_import(globals(), 'preserve_double_quotes_in_result', 'aspose.words_foss.model.fields.fieldutil', 'preserve_double_quotes_in_result')
    preserve_escaping_backslashes_in_result = _lazy_import(globals(), 'preserve_escaping_backslashes_in_result', 'aspose.words_foss.model.fields.fieldutil', 'preserve_escaping_backslashes_in_result')
    NodeCopier = _lazy_import(globals(), 'NodeCopier', 'aspose.words_foss.model.nodes.manipulation.nodecopier', 'NodeCopier')
    NodeCopierOptions = _lazy_import(globals(), 'NodeCopierOptions', 'aspose.words_foss.model.nodes.manipulation.nodecopieroptions', 'NodeCopierOptions')


class NodeRangeResultApplier(FieldResultApplier):
    def __init__(self, field: Field, result: NodeRange) -> None:
        super().__init__(field)
        self.__result: NodeRange = result

    def apply_result_core(self) -> None:
        # WORDSNET-6625 If a NodeRange is empty or void need just to exit because NodeCopier doesn't validate
        # input parameters and empty NodeRange leads to NullReferenceException.
        if self.__result is None:
            return

        if self.__result.is_void or self.__result.is_empty:
            return

        decoder_options = FieldTokenDecoderOptions.None_
        decoder_options = with_trim_double_quotes(
            decoder_options, not preserve_double_quotes_in_result(self.field.type_))
        decoder_options = with_escape_chars(
            decoder_options, not preserve_escaping_backslashes_in_result(self.field.type_))
        modifier = CompositeModifier(
            FieldTokenDecoderNodeModifier(self.__result, decoder_options),
            CommentIdsRegeneratorNodeModifier(),
            self.field.get_result_modifier())

        # WORDSNET-15968 Field updating should not affect nodes outside field results.
        end_paragraph = self.preserve_field_end_parent_paragraph()

        # Copy nodes from the source to the destination, decoding nodes.
        options = (NodeCopierOptions.UseSourceStartAncestorPr
                   | NodeCopierOptions.SkipCrossStructureAnnotations
                   | NodeCopierOptions.CloneNode
                   | NodeCopierOptions.ProlongRangeStartSectionHeadersFooters)
        NodeCopier.copy_without_fields(self.__result, self.field.end, modifier, None, False, options)

        self.restore_field_end_parent_paragraph(end_paragraph)

    def preserve_field_end_parent_paragraph(self) -> Paragraph:
        if self.field.start.parent_node is self.field.end.parent_node:
            return None

        if self.field.end.parent_node.node_type != NodeType.Paragraph:
            return None

        end_paragraph: Paragraph = self.field.end.parent_node
        end_paragraph_clone: Paragraph = end_paragraph.clone(False)

        end_paragraph_clone.insert_after(end_paragraph.first_child, None, None)
        end_paragraph.insert_previous(end_paragraph_clone)

        return end_paragraph

    def restore_field_end_parent_paragraph(self, endParagraph: Paragraph) -> None:
        if endParagraph is None:
            return

        end_paragraph_clone: Paragraph = self.field.end.parent_node

        endParagraph.insert_after(end_paragraph_clone.first_child, None, None)
        endParagraph.para_pr = end_paragraph_clone.para_pr
        endParagraph.paragraph_break_run_pr = end_paragraph_clone.paragraph_break_run_pr

        end_paragraph_clone.remove()