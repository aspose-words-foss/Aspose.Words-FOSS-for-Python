from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.text.inline import Inline
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    Inline = _lazy_import(globals(), 'Inline', 'aspose.words_foss.model.text.inline', 'Inline')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class DocumentInserter_partial_part_1:
    @staticmethod
    def apply_list(para: Paragraph, refPara: Paragraph) -> None:
        ref_list_id = int(refPara.fetch_para_attr(paraattr.ListId))
        para.para_pr[paraattr.ListId] = ref_list_id

        # Also Word resets Normal style to a ListParagraph by default.
        # See TestTableDocStartsWithPara.TestStyleInsertedParagraphs for example.
        if para.paragraph_style.style_identifier == StyleIdentifier.Normal:
            list_paragraph_style = refPara.document.styles.fetch_by_sti(StyleIdentifier.ListParagraph)
            para.para_pr[paraattr.Istd] = list_paragraph_style.istd

    @property
    def can_merge_pasted_lists(self) -> bool:
        para_before = self._DocumentInserter__para_before
        info_collector = self._DocumentInserter__info_collector

        # Exit, if we insert into paragraph that is not a list.
        if para_before is None or not para_before.is_list_item:
            return False

        # When 'AdjustSentenceAndWordSpacing' option is set to true and inserted content ends with SDT,
        # Word does not merge lists.
        # Please see TestInsertDocumentOptions.TestMergeListsLastSdt() for example.
        if self.options.adjust_sentence_and_word_spacing and info_collector.is_last_node_sdt:
            return False

        # Word merges lists only when inserts into the beginning of paragraph.
        # The exception to this rule is when first inserted node is a table.
        # In this case Word merges very first paragraph of that table.
        # Please see TestInsertDocumentOptions.TestMergeListsParagraph() and
        # TestInsertDocumentOptions.TestMergeListsTable() for example.
        if not self.is_insert_at_start and not info_collector.is_first_node_table:
            return False

        # At last, there are three different cases depending on lists existence inside inserting content:
        # 1) If source content has no any lists, then Word applies numbering to the all inserted paragraphs.
        if not info_collector.has_lists:
            return True

        # 2) If there is exactly one list inside source content and inserted content either starts or ends with this
        # list, then Word merges lists.
        if info_collector.has_single_list:
            para = info_collector.first_node
            if isinstance(para, Paragraph) and para.is_list_item:
                return True

            para = info_collector.last_node
            if isinstance(para, Paragraph) and para.is_list_item:
                return True

        # 3) In all other cases Word does not merge lists.
        return False

    def concatenate_paragraphs(self, paraBeforeImportedContent: Paragraph, firstImportedPara: Paragraph) -> None:
        # WORDSNET-19532 A concatenated paragraph should have a style name,
        # that first imported paragraph had in a source document.
        style_first_imported_para_original = self.src_doc.first_section.body.first_paragraph.paragraph_style

        # The style that should be set to the concatenated paragraph.
        dst_style = self.dst_doc.styles.find_locale_independent_match(style_first_imported_para_original)

        dst_style_run_pr_exp = dst_style.get_expanded_run_pr(RunPrExpandFlags.DocumentDefaults)
        dst_style_para_pr_exp = dst_style.get_expanded_para_pr(ParaPrExpandFlags.DocumentDefaults)

        # The imported paragraph has all properties expanded into direct attributes and collapsed
        # over the source Normal style during the importing process. But now, if we want to apply
        # a some another (not a Normal) style to the imported paragraph, then we need to recalculate
        # its attributes in accordance with the formatting of the style being applied.
        if dst_style.style_identifier != StyleIdentifier.Normal:
            for imported_node in firstImportedPara:
                if isinstance(imported_node, Inline):
                    imported_node.run_pr = imported_node.get_expanded_run_pr(RunPrExpandFlags.DocumentDefaults)
                    imported_node.run_pr.collapse(dst_style_run_pr_exp)

        # Concatenate paragraphs by moving a content of the last paragraph
        # before imported content into the first imported paragraph.
        while paraBeforeImportedContent.last_child is not None:
            # If style will be changed, then we need to recalculate direct
            # attributes of paragraph content to preserve its formatting.
            if paraBeforeImportedContent.paragraph_style.name != dst_style.name:
                inline = paraBeforeImportedContent.last_child
                if isinstance(inline, Inline):
                    inline.run_pr = inline.get_expanded_run_pr(RunPrExpandFlags.DocumentDefaults)
                    inline.run_pr.collapse(dst_style_run_pr_exp)

            firstImportedPara.prepend_child(paraBeforeImportedContent.last_child)

        # Recalculate formatting of the resulted paragraph in accordance
        # with a formatting of the new style being applied.
        run_pr_exp = firstImportedPara.get_expanded_paragraph_break_run_pr(RunPrExpandFlags.DocumentDefaults)
        run_pr_exp.collapse(dst_style_run_pr_exp)
        firstImportedPara.paragraph_break_run_pr = run_pr_exp

        para_pr_exp = firstImportedPara.get_expanded_para_pr(ParaPrExpandFlags.DocumentDefaults)
        para_pr_exp.collapse(dst_style_para_pr_exp)
        firstImportedPara.para_pr = para_pr_exp

        # At last, apply the style.
        firstImportedPara.para_pr[paraattr.Istd] = dst_style.istd

    def merge_pasted_lists(self) -> None:
        info_collector = self._DocumentInserter__info_collector
        para_before = self._DocumentInserter__para_before

        if self.options.merge_pasted_lists:
            if self.can_merge_pasted_lists:
                # If a first inserting node is a table,
                # then Word merges lists only with the very first paragraph of that table.
                if info_collector.is_first_node_table:
                    para = info_collector.imported_paragraphs[0]
                    if para.parent_table is info_collector.first_node:
                        self.apply_list(para, para_before)
                else:
                    for para in info_collector.imported_paragraphs:
                        # If content has list, then only this list must be merged,
                        # otherwise all imported paragraphs must be merged.
                        if not para.is_in_cell and (not info_collector.has_lists or para.is_list_item):
                            self.apply_list(para, para_before)

            # When source content ends with a block level SDT and inserting not at the end of a list item,
            # Word defines new list for the rest of the list items after inserted content.
            if info_collector.is_last_section and info_collector.is_last_node_sdt and not self.is_insert_at_end:
                from aspose.words_foss.model.document.documentinserter import DocumentInserter
                DocumentInserter.apply_list_def_copy(self._DocumentInserter__para_after)

    def pre_insert_formatting(self) -> None:
        if self.options.merge_pasted_lists:
            self.merge_pasted_lists()

        # By default, NodeImporter imports paragraphs as if SmartStyleBehavior option is enabled.
        # If the option is disabled, then we need to process it additionally.
        # WORDSNET-22709 The option is not applicable if there is list defined in direct attributes of some paragraph
        # with the same ListDefId as in some style of this document.
        info_collector = self._DocumentInserter__info_collector
        if not self.options.smart_style_behavior or info_collector.has_style_list_in_direct_attrs:
            for para in info_collector.imported_paragraphs:
                self.process_no_smart_style(para)