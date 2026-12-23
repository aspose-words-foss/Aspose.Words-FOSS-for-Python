from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.foundation.base import arrayutil
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.formatting.paraprexpandflags import ParaPrExpandFlags
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    ParaPrExpandFlags = _lazy_import(globals(), 'ParaPrExpandFlags', 'aspose.words_foss.model.formatting.paraprexpandflags', 'ParaPrExpandFlags')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')

__ignore_attrs: list[int] = [12, 13, 14, 15, 30, 40, 10010]


@overload
def convert_to_positive_difference(para: 'Paragraph', /) -> None: ...


@overload
def convert_to_positive_difference(style: 'Style', /) -> None: ...


@overload
def convert_to_positive_difference(inlineNode: IInline, /) -> None: ...


def convert_to_positive_difference(para: 'Paragraph | Style | IInline', /) -> None:
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.styles.style import Style

    if isinstance(para, Paragraph):
        if para.paragraph_break_run_pr.format_revision is not None:
            run_pr_expand_flags = RunPrExpandFlags.DocumentDefaults
            rev_pr_expand_flags = RunPrExpandFlags.AfterChanges | RunPrExpandFlags.DocumentDefaults

            expanded_run_pr = para.get_expanded_paragraph_break_run_pr(run_pr_expand_flags)
            expanded_rev_pr = para.get_expanded_paragraph_break_run_pr(rev_pr_expand_flags)

            expanded_rev_pr.collapse(expanded_run_pr)
            para.paragraph_break_run_pr.format_revision.rev_pr = expanded_rev_pr

        if para.para_pr.format_revision is not None:
            from aspose.words_foss.model.text.parapr import ParaPr

            para_pr_expand_flags = ParaPrExpandFlags.Normal
            rev_pr_expand_flags = ParaPrExpandFlags.AfterChanges

            # In table paragraphs should not use Document Defaults.
            if not para.is_in_cell:
                para_pr_expand_flags |= ParaPrExpandFlags.DocumentDefaults
                rev_pr_expand_flags |= ParaPrExpandFlags.DocumentDefaults

            expanded_para_pr = para.get_expanded_para_pr(para_pr_expand_flags)
            expanded_rev_pr = para.get_expanded_para_pr(rev_pr_expand_flags)

            # Istd is not inherited in revisions so absence of Istd
            # in "normal" revised properties means that styled paragraph goes to Normal,
            # ensure that Normal (0) Istd is implicitly set in revision.
            rev_pr = para.para_pr.format_revision.rev_pr
            if para.para_pr.contains(paraattr.Istd) and not rev_pr.contains(paraattr.Istd):
                rev_pr.set_attr(paraattr.Istd, 0)

            if para.para_pr.istd == rev_pr.istd:
                original_list_id = int(expanded_para_pr.fetch_attr(paraattr.ListId))
                final_list_id = int(expanded_rev_pr.fetch_attr(paraattr.ListId))

                temp = ParaPr()
                expanded_rev_pr.move_to(temp, paraattr.ListId)
                expanded_rev_pr.move_to(temp, paraattr.ListLevel)

                if original_list_id != final_list_id:
                    # WORDSNET-14997 Since we remove left indent when list revision accepted we need to preserve
                    # this indent in revised properties.
                    expanded_rev_pr.move_to(temp, paraattr.LeftIndent)
                    # WORDSNET-19608 Preserve "hanging" attribute in revised properties.
                    expanded_rev_pr.move_to(temp, paraattr.FirstLineIndent)

                expanded_rev_pr.collapse(expanded_para_pr)

                # Restore saved attributes.
                temp.copy_to(expanded_rev_pr)

                para.para_pr.format_revision.rev_pr = expanded_rev_pr
        return

    if isinstance(para, Style):
        if para.para_pr.format_revision is not None:
            normal_para_pr = para.get_expanded_para_pr(ParaPrExpandFlags.DocumentDefaults)
            revised_para_pr = para.get_expanded_para_pr(
                ParaPrExpandFlags.AfterChanges | ParaPrExpandFlags.DocumentDefaults
            )

            normal_para_pr.remove(paraattr.Istd)
            revised_para_pr.remove(paraattr.Istd)

            revised_para_pr.collapse(normal_para_pr)
            para.para_pr.format_revision.rev_pr = revised_para_pr

        if para.run_pr.format_revision is not None:
            normal_run_pr = para.get_expanded_run_pr(RunPrExpandFlags.DocumentDefaults)
            revised_run_pr = para.get_expanded_run_pr(
                RunPrExpandFlags.AfterChanges | RunPrExpandFlags.DocumentDefaults
            )

            normal_run_pr.remove(fontattr.Istd)
            revised_run_pr.remove(fontattr.Istd)

            revised_run_pr.collapse(normal_run_pr)
            para.run_pr.format_revision.rev_pr = revised_run_pr
        return

    inline_node = para
    if inline_node.run_pr_i_inline.format_revision is None:
        return

    # WORDSNET-15583 Paragraph style has to be skipped on expanding when applying of style was canceled.
    # WORDSNET-24550 Paragraph style should be ignored only in "before" changes.
    before_expand_flags = RunPrExpandFlags.DocumentDefaults
    after_expand_flags = RunPrExpandFlags.DocumentDefaults | RunPrExpandFlags.AfterChanges
    if inline_node.parent_paragraph_i_inline.para_pr.has_istd_revision:
        before_expand_flags |= RunPrExpandFlags.NoParaStyle

    before_run_pr = inline_node.get_expanded_run_pr_i_inline(before_expand_flags)
    after_run_pr = inline_node.get_expanded_run_pr_i_inline(after_expand_flags)

    # WORDSNET-9784 If the style was applied during a formatting revision we should not perform collapsing.
    if after_run_pr.contains_key(fontattr.Istd):
        return

    # Convert "after" changes to positive difference.
    after_run_pr.collapse(before_run_pr)

    # WORDSNET-24550 When there is a parent paragraph style revision, then only attributes
    # that exist in direct "before" properties collection should be added as positive difference
    # to "after" changes RevPr collection.
    if inline_node.parent_paragraph_i_inline.para_pr.has_istd_revision:
        for i in range(inline_node.run_pr_i_inline.count):
            key = inline_node.run_pr_i_inline.get_key(i)
            # Skip ignorable attributes.
            if arrayutil.binary_search(__ignore_attrs, 0, len(__ignore_attrs), key) == 0:
                continue

            # Add or remove collapsed value.
            if after_run_pr[key] is not None:
                inline_node.run_pr_i_inline.format_revision.rev_pr[key] = after_run_pr[key]
            else:
                inline_node.run_pr_i_inline.format_revision.rev_pr.remove(key)
    else:
        inline_node.run_pr_i_inline.format_revision.rev_pr = after_run_pr