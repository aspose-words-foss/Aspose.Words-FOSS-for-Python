from __future__ import annotations
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.sections.sectionstart import SectionStart
from aspose.words_foss.model.markup.sdt.structureddocumenttag import StructuredDocumentTag
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import sectattr
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi.constantbidiparagraphleveloverride import ConstantBidiParagraphLevelOverride
    from aspose.foundation.bidi.ibidiparagraphleveloverride import IBidiParagraphLevelOverride
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.nodes.navigation.compositemodifier import CompositeModifier
    from aspose.words_foss.model.document.documentbuilder import DocumentBuilder
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.fields.externaldocumentmodifier import ExternalDocumentModifier
    from aspose.words_foss.model.fields.fieldcode.fieldcodexe import FieldCodeXE
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.fieldtexthelper import FieldTextHelper
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldxetextargumentdecodernodemodifier import FieldXETextArgumentDecoderNodeModifier
    from aspose.words_foss.model.importing.importformatmode import ImportFormatMode
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentryattributemodifier import IndexEntryAttributeModifier
    from aspose.words_foss.model.fields.fields.indexandtables.index.indexentrypagenumberinfo import IndexEntryPageNumberInfo
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.sections.sectpr import SectPr
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    ConstantBidiParagraphLevelOverride = _lazy_import(globals(), 'ConstantBidiParagraphLevelOverride', 'aspose.foundation.bidi.constantbidiparagraphleveloverride', 'ConstantBidiParagraphLevelOverride')
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    CompositeModifier = _lazy_import(globals(), 'CompositeModifier', 'aspose.words_foss.model.nodes.navigation.compositemodifier', 'CompositeModifier')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ExternalDocumentModifier = _lazy_import(globals(), 'ExternalDocumentModifier', 'aspose.words_foss.model.fields.externaldocumentmodifier', 'ExternalDocumentModifier')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldTextHelper = _lazy_import(globals(), 'FieldTextHelper', 'aspose.words_foss.model.fields.fieldtexthelper', 'FieldTextHelper')
    FieldXETextArgumentDecoderNodeModifier = _lazy_import(globals(), 'FieldXETextArgumentDecoderNodeModifier', 'aspose.words_foss.model.fields.fields.indexandtables.index.fieldxetextargumentdecodernodemodifier', 'FieldXETextArgumentDecoderNodeModifier')
    ImportFormatMode = _lazy_import(globals(), 'ImportFormatMode', 'aspose.words_foss.model.importing.importformatmode', 'ImportFormatMode')
    IndexEntryAttributeModifier = _lazy_import(globals(), 'IndexEntryAttributeModifier', 'aspose.words_foss.model.fields.fields.indexandtables.index.indexentryattributemodifier', 'IndexEntryAttributeModifier')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')

# The characters char.IsWhiteSpace is true for: what TrimStart and TrimEnd remove.
_CS_WHITESPACE = (
    "\t\n\x0b\x0c\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005"
    "\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000"
)


class FieldIndex_partial_part_2:
    """Part 2 of FieldIndex: the page number writing of the index field."""

    def build_page_number_base(self, pageNumberBuilder: StringBuilder, lastFieldCodeXE: FieldCodeXE, pageNumberInfo: IndexEntryPageNumberInfo, pageNumber: int, sequenceValue: int) -> None:
        write_context = self._FieldIndex__write_context
        formatted_page_number = pageNumberInfo.ref_field.format_page_number(pageNumber)
        has_sequence_name = write_context.field_code.has_sequence_name
        part = str(sequenceValue) if has_sequence_name else formatted_page_number

        self.build_page_number_part(pageNumberBuilder, part, lastFieldCodeXE, pageNumberInfo.ref_field_code)

        if has_sequence_name:
            # These parts use the same text formatting, so append them right away.
            pageNumberBuilder.append(write_context.field_code.sequence_separator)
            pageNumberBuilder.append(formatted_page_number)

    def build_page_number_part(self, pageNumberBuilder: StringBuilder, part: str, lastFieldCodeXE: FieldCodeXE, currentFieldCodeXE: FieldCodeXE) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        if ((FieldIndex.need_invert_bold(currentFieldCodeXE) != FieldIndex.need_invert_bold(lastFieldCodeXE))
                or (FieldIndex.need_invert_italic(currentFieldCodeXE) != FieldIndex.need_invert_italic(lastFieldCodeXE))):
            self.write_page_number_part(pageNumberBuilder, lastFieldCodeXE)

        pageNumberBuilder.append(part)

    def copy_subentry_nodes(self, range: NodeRange, refNode: Node, styleIdentifier: StyleIdentifier) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        composite_modifier = CompositeModifier(
            FieldXETextArgumentDecoderNodeModifier(range),
            IndexEntryAttributeModifier(styleIdentifier, self.document.styles))

        if range.document is not self.document:
            composite_modifier.add_modifier(
                ExternalDocumentModifier(
                    range.document,
                    self.document,
                    ImportFormatMode.UseDestinationStyles))

        FieldIndex.LinearNodeCopier.copy(range, composite_modifier, refNode)

    def end_write_page_number(self, pageNumberBuilder: StringBuilder, pageNumberInfo: IndexEntryPageNumberInfo) -> None:
        self.write_page_number_part(pageNumberBuilder, pageNumberInfo.ref_field_code)
        self._FieldIndex__write_context.end_write_page_number()

    def get_bidi_paragraph_level_override(self) -> IBidiParagraphLevelOverride:
        # Experiments with MS Word show that SectPr.Bidi influences on this.
        parent_section = self.start.get_ancestor(NodeType.Section)
        return ConstantBidiParagraphLevelOverride.get_instance(parent_section.sect_pr.bidi)

    def get_page_number_builder(self) -> StringBuilder:
        write_context = self._FieldIndex__write_context
        if write_context.use_page_number_list_separator:
            separator = write_context.field_code.page_number_list_separator
        else:
            separator = write_context.field_code.page_number_separator
        return StringBuilder(separator)

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        if switchName in (FieldIndex._FieldIndex__run_subentries_on_same_line_switch,
                          FieldIndex._FieldIndex__use_yomi_switch):
            return FieldSwitchType.Flag
        if switchName in (FieldIndex._FieldIndex__bookmark_name_switch,
                          FieldIndex._FieldIndex__number_of_columns_switch,
                          FieldIndex._FieldIndex__sequence_separator_switch,
                          FieldIndex._FieldIndex__page_number_separator_switch,
                          FieldIndex._FieldIndex__entry_type_switch,
                          FieldIndex._FieldIndex__page_range_separator_switch,
                          FieldIndex._FieldIndex__heading_switch,
                          FieldIndex._FieldIndex__cross_reference_separator_switch,
                          FieldIndex._FieldIndex__page_number_list_separator_switch,
                          FieldIndex._FieldIndex__letter_range_switch,
                          FieldIndex._FieldIndex__sequence_name_switch,
                          FieldIndex._FieldIndex__language_id_switch):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @staticmethod
    def insert_section(builder: DocumentBuilder, columnsSectPr: SectPr) -> SectPr:
        StructuredDocumentTag.convert_outer_sdts_to_ranges(builder.current_node)

        old_sect_pr = SectPr()
        builder.current_section.sect_pr.mirror_to(
            old_sect_pr,
            sectattr.Columns,
            sectattr.ColumnsCount,
            sectattr.ColumnsSpacing,
            sectattr.ColumnsEvenlySpaced)

        builder.insert_section(SectionStart.Continuous)

        new_sect_pr = builder.current_section.sect_pr
        columnsSectPr.mirror_to(
            new_sect_pr,
            sectattr.Columns,
            sectattr.ColumnsCount,
            sectattr.ColumnsSpacing,
            sectattr.ColumnsEvenlySpaced)
        # Deep clone columns (complex attr).
        columnsSectPr.expand_to_inclusive(new_sect_pr, sectattr.Columns)

        return old_sect_pr

    @staticmethod
    def trim_subentry_nodes(startNode: Node, endNode: Node, isForward: bool) -> None:
        node = startNode
        while node.node_type == NodeType.Run:
            run = node

            # The node can be removed below so advance to the next one here.
            node = node.get_nearest_sibling(isForward)

            # All of the whitespaces are replaced with spaces by FieldXETextArgumentDecoder
            # so check for spaces only as it works faster.
            if stringutil.contains_only_spaces(run.text):
                run.remove()
                if run is endNode:
                    break
            else:
                run.text = run.text.lstrip(_CS_WHITESPACE) if isForward else run.text.rstrip(_CS_WHITESPACE)
                break

    def write_page_number_part(self, pageNumberBuilder: StringBuilder, fieldCodeXE: FieldCodeXE) -> None:
        from aspose.words_foss.model.fields.fields.indexandtables.fieldindex import FieldIndex

        write_context = self._FieldIndex__write_context
        if pageNumberBuilder.length == 0:
            return

        # Flush the buffer.
        page_number_part = pageNumberBuilder.to_string()
        pageNumberBuilder.length = 0

        invert_bold = FieldIndex.need_invert_bold(fieldCodeXE)
        invert_italic = FieldIndex.need_invert_italic(fieldCodeXE)

        # If there are no font attrs to invert, write the part right away.
        if not invert_bold and not invert_italic:
            FieldTextHelper.write_text_bidi_aware(self, write_context.document_builder, page_number_part)
            return

        # Save current font attrs.
        run_pr = write_context.document_builder.get_run_pr_copy()

        # Invert font attrs where needed.
        is_bidi_text_supported = write_context.document_builder.document.field_options.is_bidi_text_supported_on_update
        if invert_bold:
            FieldIndex.invert_attr_bool_ex(write_context.document_builder, fontattr.Bold)
        if invert_italic:
            FieldIndex.invert_attr_bool_ex(write_context.document_builder, fontattr.Italic)
        if invert_bold and is_bidi_text_supported:
            FieldIndex.invert_attr_bool_ex(write_context.document_builder, fontattr.BoldBi)
        if invert_italic and is_bidi_text_supported:
            FieldIndex.invert_attr_bool_ex(write_context.document_builder, fontattr.ItalicBi)

        FieldTextHelper.write_text_bidi_aware(self, write_context.document_builder, page_number_part)

        # Restore old font attrs.
        write_context.document_builder.set_font(run_pr, False)

    def write_page_number_range(self, pageNumberInfo: IndexEntryPageNumberInfo, firstSequenceValue: int, lastSequenceValue: int) -> None:
        write_context = self._FieldIndex__write_context
        first_page_number_info = (write_context.current_single_page_number_info
                                  if write_context.has_current_single_page_number_info
                                  else pageNumberInfo)

        pageNumberBuilder = self.get_page_number_builder()

        self.build_page_number_base(
            pageNumberBuilder,
            None,
            first_page_number_info,
            first_page_number_info.first_page_number,
            firstSequenceValue)

        self.build_page_number_part(
            pageNumberBuilder,
            write_context.field_code.page_range_separator,
            first_page_number_info.ref_field_code,
            None)

        self.build_page_number_base(
            pageNumberBuilder,
            None,
            pageNumberInfo,
            pageNumberInfo.last_page_number,
            lastSequenceValue)

        self.end_write_page_number(pageNumberBuilder, pageNumberInfo)

    def write_page_number_replacement(self, refNode: Node, fieldCodeXE: FieldCodeXE, styleIdentifier: StyleIdentifier) -> None:
        write_context = self._FieldIndex__write_context
        if write_context.use_page_number_list_separator:
            separator = write_context.field_code.page_number_list_separator
        elif self.has_page_number_separator:
            # MS Word uses page number separator here if it is overridden.
            separator = write_context.field_code.page_number_separator
        else:
            # MS Word uses cross reference separator only if page number separator is not overridden.
            separator = write_context.field_code.cross_reference_separator

        FieldTextHelper.write_text_bidi_aware(self, write_context.document_builder, separator)
        self.copy_subentry_nodes(fieldCodeXE.page_number_replacement_range, refNode, styleIdentifier)
        write_context.end_write_page_number()

    def write_page_range_bookmark_error(self, pageNumberInfo: IndexEntryPageNumberInfo, sequenceValue: int) -> None:
        write_context = self._FieldIndex__write_context
        pageNumberBuilder = self.get_page_number_builder()
        self.write_page_number_part(pageNumberBuilder, None)

        # Save current font properties.
        run_pr = write_context.document_builder.get_run_pr_copy()

        # Set bold formatting for the error message.
        run_attr_source = write_context.document_builder
        run_attr_source.set_run_attr(fontattr.Bold, AttrBoolEx.True_)
        if write_context.document_builder.document.field_options.is_bidi_text_supported_on_update:
            run_attr_source.set_run_attr(fontattr.BoldBi, AttrBoolEx.True_)

        FieldTextHelper.write_text_bidi_aware(self, write_context.document_builder, "Error! Not a valid bookmark in entry on page ")

        # Restore font properties.
        write_context.document_builder.set_font(run_pr, False)

        self.build_page_number_base(
            pageNumberBuilder,
            None,
            pageNumberInfo,
            pageNumberInfo.first_page_number,
            sequenceValue)

        self.end_write_page_number(pageNumberBuilder, pageNumberInfo)

    def write_single_page_number(self, sequenceValue: int) -> None:
        write_context = self._FieldIndex__write_context
        if not write_context.has_current_single_page_number_info:
            return

        pageNumberBuilder = self.get_page_number_builder()
        pageNumberInfo = write_context.current_single_page_number_info

        self.build_page_number_base(
            pageNumberBuilder,
            None,
            pageNumberInfo,
            pageNumberInfo.first_page_number,
            sequenceValue)
        self.end_write_page_number(pageNumberBuilder, pageNumberInfo)