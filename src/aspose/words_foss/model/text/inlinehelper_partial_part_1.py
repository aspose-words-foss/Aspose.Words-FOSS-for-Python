from __future__ import annotations

from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags


@overload
def expand_run_pr(inline: IInline, dstRunPr: RunPr, flags: RunPrExpandFlags, /) -> None: ...
@overload
def expand_run_pr(para: Paragraph, dstRunPr: RunPr, flags: RunPrExpandFlags, /) -> None: ...
@overload
def expand_run_pr(doc: DocumentBase, parentPara: Paragraph, runPr: RunPr, dstRunPr: RunPr, flags: RunPrExpandFlags, /) -> None: ...
def expand_run_pr(inline: IInline | Paragraph | DocumentBase, dstRunPr: RunPr | Paragraph, flags: RunPrExpandFlags | RunPr, dstRunPr_4: RunPr = ..., flags_5: RunPrExpandFlags = ..., /) -> None:
    if dstRunPr_4 is ...:
        # The 3-argument forms hand over to the 5-argument form.
        from aspose.words_foss.model.text import paragraph

        if isinstance(inline, paragraph.Paragraph):
            expand_run_pr(inline.document, inline, inline.paragraph_break_run_pr, dstRunPr, flags)
        else:
            expand_run_pr(inline.document_i_inline, inline.parent_paragraph_i_inline, inline.run_pr_i_inline, dstRunPr, flags)
        return

    from aspose.words_foss.model.formatting import attrboolex
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.nodes import nodetype
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.text import runpr
    from aspose.words_foss.model.formatting import runprexpandflags
    from aspose.words_foss.model.styles import styleidentifier
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.styles import styletype
    from aspose.words_foss.model.styles import tablestyle

    doc = inline
    parent_para = dstRunPr
    run_pr = flags
    dst_run_pr = dstRunPr_4
    flags = flags_5

    styles = doc.styles

    char_style = inlinehelper.get_character_style(doc, run_pr, flags, False)

    is_expand_para_style = (flags & runprexpandflags.RunPrExpandFlags.NoParaStyle) == 0
    para_style = (
        inlinehelper.get_para_style(parent_para, flags)
        if is_expand_para_style
        else styles.get_by_istd(styleindex.Normal, False)
    )

    table_style = inlinehelper.get_table_style(parent_para)

    direct_run_pr = run_pr.get_source_run_pr(flags)

    # When layout renders revisions it needs to know if the run has them.
    if (flags & runprexpandflags.RunPrExpandFlags.Revised) != 0 and run_pr.has_format_revision:
        dst_run_pr.format_revision = run_pr.format_revision.deep_clone_complex_attr()

    contains_font_size_not_in_global_defaults = dst_run_pr.contains_any_key(fontattr.Size, fontattr.SizeBi)
    direct_formatting = (flags & runprexpandflags.RunPrExpandFlags.NoDirectFormatting) == 0

    # Reset flag immediately as we need to ignore direct formatting only for this entity.
    flags &= ~runprexpandflags.RunPrExpandFlags.NoDirectFormatting

    is_expand_document_defaults = (flags & runprexpandflags.RunPrExpandFlags.DocumentDefaults) != 0
    defaults = styles.default_run_pr if is_expand_document_defaults else runpr.RunPr()

    contains_font_size_not_in_global_defaults |= defaults.contains_any_key(fontattr.Size, fontattr.SizeBi)

    is_expand_global_defaults = (flags & runprexpandflags.RunPrExpandFlags.GlobalDefaults) != 0
    defaults.expand_to(dst_run_pr, is_expand_global_defaults)

    # Expand font formatting from the table style if needed.
    if (flags & runprexpandflags.RunPrExpandFlags.NoTableStyle) == 0:
        if parent_para is not None:
            cell = parent_para.parent_cell
            if cell is not None:
                table = cell.parent_table
                if table is not None:
                    table_style = table_style if isinstance(table_style, tablestyle.TableStyle) else None
                    if table_style is not None:
                        table_style.expand_run_pr(cell, dst_run_pr)
                        contains_font_size_not_in_global_defaults |= table_style.run_pr.contains_any_key(fontattr.Size, fontattr.SizeBi)

    if para_style is not None:
        # WORDSNET-5894 Use Normal style in case Character style is applied to paragraph.
        if para_style.type_ == styletype.StyleType.Character:
            para_style = styles.get_by_sti(styleidentifier.StyleIdentifier.Normal, False)

        if contains_font_size_not_in_global_defaults and inlinehelper.is_ignore_normal_font_size(
            doc, table_style if isinstance(table_style, tablestyle.TableStyle) else None
        ):
            flags |= runprexpandflags.RunPrExpandFlags.IgnoreNormalFontSize

        # The defaults have been expanded already, so clear their flags for the paragraph style.
        para_flags = flags & (~runprexpandflags.RunPrExpandFlags.DocumentDefaults & ~runprexpandflags.RunPrExpandFlags.GlobalDefaults)
        para_style.expand_run_pr(dst_run_pr, para_flags)

    # WORDSNET-6033 Paragraph style (part of linked style) assigned to run. Ignore such style.
    if char_style is not None and char_style.type_ != styletype.StyleType.Paragraph:
        is_ignore_hyperlink_char_style = (flags & runprexpandflags.RunPrExpandFlags.IgnoreHyperlinkCharStyle) != 0
        is_ignore_char_style = is_ignore_hyperlink_char_style and (char_style.style_identifier == styleidentifier.StyleIdentifier.Hyperlink)
        if not is_ignore_char_style:
            # WORDSNET-25424 Expand style revised properties if requested.
            is_revised = (flags & runprexpandflags.RunPrExpandFlags.Revised) != 0
            char_style.expand_run_pr(
                dst_run_pr,
                runprexpandflags.RunPrExpandFlags.Revised if is_revised else runprexpandflags.RunPrExpandFlags.Normal,
            )
        else:
            # WORDSNET-14332 Mimic MSW: AllCaps is set if AllCaps or SmallCaps of the hyperlink style is true.
            if (not dst_run_pr.contains(fontattr.AllCaps) and char_style.font.all_caps) or (
                not dst_run_pr.contains(fontattr.SmallCaps) and char_style.font.small_caps
            ):
                dst_run_pr.set_attr(fontattr.AllCaps, attrboolex.AttrBoolEx.True_)

            # WORDSNET-24506 Font family of the Hyperlink style shouldn't be ignored.
            for attribute in runpr.RunPr.FontNameAttributes:
                value = char_style.get_font_attr(attribute, False)
                if value is not None:
                    dst_run_pr.set_attr(attribute, value)

    # Format revision may reference a different style, so direct attributes are handled here.
    # If NoDirectFormatting is set, direct attributes are not expanded.
    if direct_formatting:
        if direct_run_pr.has_format_revision and (flags & runprexpandflags.RunPrExpandFlags.Revised) != 0:
            src = attrcollectionextension.clone(direct_run_pr)
            src.accept_format_revision()
            src.expand_to(dst_run_pr)

            # Insert, delete, format and move revisions are copied so the code knows the run must be rendered accordingly.
            if direct_run_pr.has_delete_revision:
                dst_run_pr.set_attr(revisionattr.DeleteRevision, direct_run_pr.delete_revision.deep_clone_complex_attr())
            if direct_run_pr.has_insert_revision:
                dst_run_pr.set_attr(revisionattr.InsertRevision, direct_run_pr.insert_revision.deep_clone_complex_attr())
            if direct_run_pr.has_format_revision:
                dst_run_pr.set_attr(revisionattr.FormatRevision, direct_run_pr.format_revision.deep_clone_complex_attr())
            if direct_run_pr.has_move_from_revision:
                dst_run_pr.set_attr(revisionattr.MoveFromRevision, direct_run_pr.move_from_revision.deep_clone_complex_attr())
            if direct_run_pr.has_move_to_revision:
                dst_run_pr.set_attr(revisionattr.MoveToRevision, direct_run_pr.move_to_revision.deep_clone_complex_attr())
        else:
            direct_run_pr.expand_to(dst_run_pr)
            direct_run_pr.theme_color_inheritance_hack(dst_run_pr)

    inlinehelper.exclude_solid_text_fill_inheritance(dst_run_pr, direct_run_pr)

    # Special handling for run in comments.
    is_change_comments_size = (flags & runprexpandflags.RunPrExpandFlags.NoChangeCommentSize) == 0
    if is_change_comments_size and (parent_para is not None) and (parent_para.get_ancestor(nodetype.NodeType.Comment) is not None):
        comment_style = styles.get_by_sti(styleidentifier.StyleIdentifier.BalloonText, False)
        if comment_style is not None:
            comment_style.run_pr.mirror_to(dst_run_pr, fontattr.Size)
            comment_style.run_pr.mirror_to(dst_run_pr, fontattr.SizeBi)


def get_attr_from_paragraph_style(inline: IInline, fontAttr: int) -> object:
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.styles import styleidentifier

    parent_para = inline.parent_paragraph_i_inline

    if parent_para is None:
        return None

    style = parent_para.paragraph_style
    if style.style_identifier == styleidentifier.StyleIdentifier.Normal and inlinehelper.is_size_key(fontAttr):
        value = inlinehelper.get_table_or_default_font_size(parent_para, fontAttr)
        if value is not None:
            return value

    return style.get_font_attr(fontAttr, False)