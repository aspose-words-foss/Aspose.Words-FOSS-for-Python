from __future__ import annotations

from typing import overload

from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.rw import formatrevisionutil
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.nodes import nodeutil
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.themes.theme import Theme
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    formatrevisionutil = _lazy_import(globals(), 'formatrevisionutil', 'aspose.words_foss.rw', 'formatrevisionutil')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    nodeutil = _lazy_import(globals(), 'nodeutil', 'aspose.words_foss.model.nodes', 'nodeutil')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    ListTemplate = _lazy_import(globals(), 'ListTemplate', 'aspose.words_foss.model.lists.listtemplate', 'ListTemplate')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')
    Theme = _lazy_import(globals(), 'Theme', 'aspose.words_foss.model.themes.theme', 'Theme')


class FormattingDifferenceCalculator_partial_part_2:
    @overload
    def apply(self, srcInline: IInline, dstInline: IInline, /) -> None: ...
    @overload
    def apply(self, srcPara: Paragraph, dstPara: Paragraph, /) -> None: ...
    def apply(self, srcInline: IInline | Paragraph, dstInline: IInline | Paragraph, /) -> None:
        from aspose.words_foss.model.importing.formattingdifferencecalculator import FormattingDifferenceCalculator

        revision_attrs = FormattingDifferenceCalculator._FormattingDifferenceCalculator__revision_attrs
        if isinstance(srcInline, Paragraph):
            src_para = srcInline
            dst_para = dstInline
            # Word does not expand style difference in original revision.
            # It just creates style if it is a builtIn style or imports it,
            # if it is a user defined style.
            if src_para.para_pr.has_format_revision:
                if src_para.para_pr.istd != 0:
                    dst_para.para_pr.istd = self.import_or_create_style(src_para.paragraph_style).istd
                # Calculate revised ParaPr.
                rev_pr = dst_para.para_pr.format_revision.rev_pr
                rev_pr.clear()
                self.get_para_pr_diff(src_para, True).expand_to(rev_pr)
                # We store in model difference between original and revised attributes.
                formatrevisionutil.convert_to_positive_difference(dst_para)
            else:
                para_pr_diff = self.get_para_pr_diff(src_para, False)
                # Preserve edit revisions when revision tracking is enabled for the destination.
                if dst_para.para_pr.has_revisions:
                    dst_para.para_pr.mirror_to(para_pr_diff, *revision_attrs)
                dst_para.para_pr = para_pr_diff

            if src_para.paragraph_break_run_pr.has_format_revision:
                # Calculate revised ParagraphBreakRunPr.
                rev_pr = dst_para.paragraph_break_run_pr.format_revision.rev_pr
                rev_pr.clear()
                self.get_paragraph_break_run_pr_diff(src_para, True).expand_to(rev_pr)
                # We store in model difference between original and revised attributes.
                rev_pr.collapse(dst_para.paragraph_break_run_pr)
            else:
                # Calculate ParagraphBreakRunPr difference between source and destination documents.
                break_run_pr_diff = self.get_paragraph_break_run_pr_diff(src_para, False)
                # Preserve edit revisions when revision tracking is enabled for the destination.
                if dst_para.paragraph_break_run_pr.has_revisions:
                    dst_para.paragraph_break_run_pr.mirror_to(break_run_pr_diff, *revision_attrs)
                dst_para.paragraph_break_run_pr = break_run_pr_diff
        else:
            run_pr_diff = self.get_run_pr_diff(srcInline, False)
            # Preserve edit revisions when revision tracking is enabled for the destination.
            if dstInline.run_pr_i_inline.has_revisions:
                dstInline.run_pr_i_inline.mirror_to(run_pr_diff, *revision_attrs)
            dstInline.run_pr_i_inline = run_pr_diff

            if srcInline.run_pr_i_inline.has_format_revision:
                rev_pr = dstInline.run_pr_i_inline.format_revision.rev_pr
                rev_pr.clear()
                self.get_run_pr_diff(srcInline, True).expand_to(rev_pr)
                # We store in model difference between original and revised attributes.
                rev_pr.collapse(dstInline.run_pr_i_inline)

    def get_normal_run_pr(self, flags: RunPrExpandFlags) -> RunPr:
        if (flags & RunPrExpandFlags.DocumentDefaults) != 0:
            return self._FormattingDifferenceCalculator__exp_normal_with_defaults.run_pr
        return self._FormattingDifferenceCalculator__exp_normal.run_pr

    def get_para_pr_diff(self, srcPara: Paragraph, isRevised: bool) -> ParaPr:
        from aspose.words_foss.model.importing.formattingdifferencecalculator import FormattingDifferenceCalculator

        context = self._FormattingDifferenceCalculator__context
        # WORDSNET-20066 Global defaults are excluded from the expanding.
        expand_flags = ParaPrExpandFlags.Normal

        if srcPara.parent_table is not None:
            # If we import only paragraph itself, without parent table,
            # we should ignore parent table properties on expand.
            if nodeutil.is_ancestor_or_self(srcPara.parent_table, context.topmost_node):
                expand_flags |= ParaPrExpandFlags.ExpandTableStyle

        # Defaults values of documents have to be taken in attention at any case.
        expand_flags |= ParaPrExpandFlags.DocumentDefaults

        # We treat attributes as 'final' when there is no formatting revision,
        # so we use 'revised' flag, because revision can be in a some parent style.
        if not srcPara.para_pr.has_format_revision or isRevised:
            expand_flags |= ParaPrExpandFlags.Revised

        diff_para_pr = srcPara.get_expanded_para_pr(expand_flags)

        # Calculate difference with the destination Normal style.
        dst_normal_para_pr = self.get_normal_para_pr(expand_flags)
        # WORDSNET-25741 We do not collapse in Merger, see details in GetRunPrDiff().
        if context.import_format_options.is_merger:
            # WORDSNET-26603 We preserve some styles in Merger, so destination
            # style will not be 'Normal' as usual and we have to check this case.
            if self.is_non_removable_merger_istd(srcPara.para_pr.istd):
                # WORDSNET-26667. Replace the style with the correct one from the destination document.
                diff_para_pr.istd = self.get_dst_istd(srcPara)
                dst_style = context.dst_styles.get_by_istd(diff_para_pr.istd, False)
                if dst_style is not None:
                    dst_normal_para_pr = dst_style.get_expanded_para_pr(expand_flags)

            for key in dst_normal_para_pr.get_keys():
                diff_para_pr.set_attr_no_override(key, ParaPr.fetch_default_attr(key))

            # WORDSNET-25832 Despite we expand Style into direct attributes, Word displays differently
            # paragraphs depending on either the following styles are set explicitly, or not.
            if not self.is_non_removable_merger_istd(srcPara.para_pr.istd):
                diff_para_pr.remove(paraattr.Istd)
            elif styleindex.is_heading_istd(diff_para_pr.istd):
                # Forced to avoid failing Test25832. See DocumentPostLoader.FixUpParagraphOutlineLevel().
                diff_para_pr.remove(paraattr.OutlineLevel)
        else:
            diff_para_pr.collapse(dst_normal_para_pr)
            diff_para_pr.remove(paraattr.Istd)

        # Remove floating attributes in TextBoxes. See for details Paragraph.GetExpandedParaPr().
        if srcPara.is_in_shape:
            diff_para_pr.remove_floating_attrs()

        # Restore non-collapsible attribute. See StyleCollection.CopyParaPr() for details.
        src_para_pr = srcPara.para_pr.format_revision.rev_pr if isRevised else srcPara.para_pr
        src_para_pr.mirror_to(
            diff_para_pr,
            *FormattingDifferenceCalculator._FormattingDifferenceCalculator__non_collapsible_para_keys,
        )

        # Import list.
        self.import_list(srcPara, diff_para_pr)

        if (expand_flags & ParaPrExpandFlags.ExpandTableStyle) != 0:
            # Mimic Word behavior, see comments in GetRunPrDiff() for details.
            dst_table_style = self.import_parent_table_style(srcPara)
            self.remove_equal_attrs(diff_para_pr, dst_table_style, isRevised)

        return diff_para_pr

    def get_paragraph_break_run_pr_diff(self, srcPara: Paragraph, isRevised: bool) -> RunPr:
        context = self._FormattingDifferenceCalculator__context
        # Expand with global defaults to get rid of extra global default properties
        # on collapsing with destination Normal style.
        expand_flags = RunPrExpandFlags.DocumentDefaults | RunPrExpandFlags.NoChangeCommentSize
        # WORDSNET-25741 We do not collapse attributes in Merger mode.
        if not context.import_format_options.is_merger:
            expand_flags |= RunPrExpandFlags.GlobalDefaults

        is_import_parent_table = (srcPara.parent_table is not None) and nodeutil.is_ancestor_or_self(
            srcPara.parent_table, context.topmost_node
        )
        if not is_import_parent_table:
            expand_flags |= RunPrExpandFlags.NoTableStyle

        # We treat attributes as 'final' when there is no formatting revision,
        # so we use 'revised' flag, because revision can be in a some parent style.
        if not srcPara.paragraph_break_run_pr.has_format_revision or isRevised:
            expand_flags |= RunPrExpandFlags.Revised

        diff_run_pr = srcPara.get_expanded_paragraph_break_run_pr(expand_flags)

        if context.is_theme_fonts_different:
            Theme.apply(context.src_doc.get_theme_internal(), diff_run_pr)

        # WORDSNET-17186 We should not apply Themes to a destination Normal attributes.
        dst_normal_run_pr = self.get_normal_run_pr(expand_flags)

        # Mimic Word behavior and calculate difference with the destination Normal style.
        # WORDSNET-25741 We do not collapse in Merger, see details in GetRunPrDiff().
        if context.import_format_options.is_merger:
            # WORDSNET-26603 We preserve some styles in Merger.
            para_istd = int(srcPara.fetch_para_attr(paraattr.Istd, RevisionsView.Final))
            if self.is_non_removable_merger_istd(para_istd):
                dst_style = context.dst_styles.get_by_istd(para_istd, False)
                if dst_style is not None:
                    dst_normal_run_pr = dst_style.get_expanded_run_pr(expand_flags)

            for key in dst_normal_run_pr.get_keys():
                diff_run_pr.set_attr_no_override(key, RunPr.get_default_attr(key))
        else:
            diff_run_pr.collapse(dst_normal_run_pr)

        diff_run_pr.remove(fontattr.Istd)

        # Restore non-collapsible attributes. See StyleCollection.CopyRunPr() for details.
        src_break_run_pr = (
            srcPara.paragraph_break_run_pr.format_revision.rev_pr
            if isRevised
            else srcPara.paragraph_break_run_pr
        )
        src_break_run_pr.mirror_to(diff_run_pr, *RunPr.NonCollapsibleFontKeys)

        if is_import_parent_table:
            # Mimic Word behavior, see comments in GetRunPrDiff() for details.
            dst_table_style = self.import_parent_table_style(srcPara)
            self.remove_equal_attrs(diff_run_pr, dst_table_style, isRevised)

        return diff_run_pr

    def get_run_pr_diff(self, srcInline: IInline, isRevised: bool) -> RunPr:
        context = self._FormattingDifferenceCalculator__context
        expand_flags = RunPrExpandFlags.NoChangeCommentSize
        # Expand with global defaults to get rid of extra global default properties
        # on collapsing with destination Normal style.
        # WORDSNET-25741 We do not collapse attributes in Merger mode.
        if not context.import_format_options.is_merger:
            expand_flags |= RunPrExpandFlags.GlobalDefaults

        # We treat attributes as 'final' when there is no formatting revision,
        # so we use 'revised' flag, because revision can be in a some parent style.
        if not srcInline.run_pr_i_inline.has_format_revision or isRevised:
            expand_flags |= RunPrExpandFlags.Revised

        # When we import just some inline node, without its parent paragraph, we should not take into
        # account properties of that paragraph.
        parent_para = srcInline.parent_paragraph_i_inline
        is_import_parent_para = (parent_para is not None) and nodeutil.is_ancestor_or_self(
            parent_para, context.topmost_node
        )
        if is_import_parent_para:
            expand_flags |= RunPrExpandFlags.DocumentDefaults
        else:
            expand_flags |= RunPrExpandFlags.NoParaStyle

        is_import_parent_table = is_import_parent_para and (parent_para.parent_table is not None) and (
            nodeutil.is_ancestor_or_self(parent_para.parent_table, context.topmost_node)
        )
        if not is_import_parent_table:
            expand_flags |= RunPrExpandFlags.NoTableStyle

        # WORDSNET-28135 Ignore Hyperlink style in TOC for Merger feature.
        if context.import_format_options.is_merger and self.is_in_toc and self.is_in_hyperlink:
            expand_flags |= RunPrExpandFlags.IgnoreHyperlinkCharStyle

        diff_run_pr = srcInline.get_expanded_run_pr_i_inline(expand_flags)

        context.apply_theme_difference(diff_run_pr)

        # WORDSNET-17186 We should not apply Themes to a destination Normal attributes.
        dst_normal_run_pr = self.get_normal_run_pr(expand_flags)

        # Mimic Word behavior and calculate difference with the destination Normal style.
        # WORDSNET-25741 Do not collapse in Merger mode, to preserve exactly source formatting.
        if context.import_format_options.is_merger:
            # WORDSNET-26603 We preserve some styles in Merger.
            src_para_istd = int(
                srcInline.parent_paragraph_i_inline.fetch_para_attr(paraattr.Istd, RevisionsView.Final)
            )
            if self.is_non_removable_merger_istd(src_para_istd):
                dst_para_istd = self.get_dst_istd(srcInline.parent_paragraph_i_inline)
                dst_style = context.dst_styles.get_by_istd(dst_para_istd, False)
                if dst_style is not None:
                    dst_normal_run_pr = dst_style.get_expanded_run_pr(expand_flags)

            for key in dst_normal_run_pr.get_keys():
                diff_run_pr.set_attr_no_override(key, RunPr.get_default_attr(key))
        else:
            # WORDSNET-27678 Don't collapse revised attributes that also exist
            # in before-changes attributes over a destination Normal style.
            keys_to_ignore = srcInline.run_pr_i_inline.get_keys() if isRevised else []
            diff_run_pr.collapse(dst_normal_run_pr, *keys_to_ignore)

        diff_run_pr.remove(fontattr.Istd)

        # Restore non-collapsible attributes. See StyleCollection.CopyRunPr() for details.
        src_run_pr = (
            srcInline.run_pr_i_inline.format_revision.rev_pr
            if isRevised
            else srcInline.run_pr_i_inline
        )
        src_run_pr.mirror_to(diff_run_pr, *RunPr.NonCollapsibleFontKeys)

        if is_import_parent_table:
            # Mimic Word behavior: remove attributes equal to the imported parent table style.
            dst_table_style = self.import_parent_table_style(parent_para)
            self.remove_equal_attrs(diff_run_pr, dst_table_style, isRevised)

        return diff_run_pr

    def import_list(self, srcPara: Paragraph, dstParaPr: ParaPr) -> None:
        context = self._FormattingDifferenceCalculator__context
        if dstParaPr.contains(paraattr.ListId):
            # WORDSNET - 26044 We clone ParaPr to avoid the source ParaPr mutation during ImportList().
            para_pr_clone = attrcollectionextension.clone(dstParaPr)
            from aspose.words_foss.model.importing.nodeimporter import NodeImporter

            NodeImporter.import_list(para_pr_clone, dstParaPr, context)
        else:
            # WORDSNET-27734 When there is no ListId set in direct attributes of a destination paragraph,
            # Word also checks the destination style of the imported paragraph.
            default_list_id = 1
            default_list_level = 0

            dst_istd = self.get_dst_istd(srcPara)
            dst_style = context.dst_styles.get_by_istd(dst_istd, False)
            if dst_style is None:
                return

            if dst_style.para_pr.list_id == 0:
                return

            if context.dst_lists.get_list_by_list_id(default_list_id) is None:
                dstParaPr.list_id = context.dst_lists.add(ListTemplate.NumberDefault).list_id
            else:
                dstParaPr.list_id = default_list_id

            dstParaPr.list_level = default_list_level

    @staticmethod
    def is_ignorable_size_and_justification(key: int, value: object) -> bool:
        if key == fontattr.SizeBi or key == fontattr.Size:
            return int(value) == 24
        if key == paraattr.Alignment:
            return value == ParagraphAlignment.Left
        return False

    def remove_equal_attrs(self, attrs: AttrCollection, tableStyle: Style, isRevised: bool) -> None:
        if tableStyle is None:
            return

        context = self._FormattingDifferenceCalculator__context
        is_ignore_normal_size_and_justification = inlinehelper.is_ignore_normal_font_size(
            context.dst_doc, tableStyle
        )

        is_run_attrs = isinstance(attrs, RunPr)
        table_style_attrs = tableStyle.run_pr if is_run_attrs else tableStyle.para_pr
        if isRevised and table_style_attrs.has_format_revision:
            table_style_attrs = table_style_attrs.format_revision.rev_pr

        normal_attrs = None
        normal = self._FormattingDifferenceCalculator__normal
        if normal is not None:
            normal_attrs = normal.run_pr if is_run_attrs else normal.para_pr

        for i in range(attrs.count - 1, -1, -1):
            key = attrs.get_key(i)
            table_val = table_style_attrs[key]
            if table_val is None:
                continue

            normal_val = normal_attrs[key] if normal_attrs is not None else None
            # WORDSNET-19927 / WORDSNET-23366: remove equal to table style attribute only when
            # this attribute is not overridden by the Normal style.
            if normal_val is None or (
                is_ignore_normal_size_and_justification
                and self.is_ignorable_size_and_justification(key, normal_val)
            ):
                if table_val == attrs[key]:
                    attrs.remove_at(i)