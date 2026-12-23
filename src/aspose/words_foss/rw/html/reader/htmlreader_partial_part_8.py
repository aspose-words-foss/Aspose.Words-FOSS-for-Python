from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import revisionattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    revisionattr = _lazy_import(globals(), 'revisionattr', 'aspose.words_foss.model.formatting', 'revisionattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class HtmlReader_partial_part_8:
    def apply_font_formatting(self, allowTextDecoration: bool) -> None:
        builder = self._HtmlReader__builder
        style_resolver = self._HtmlReader__style_resolver
        settings = self._HtmlReader__settings

        # When we are at the end of the current paragraph or it is empty, setting its font also affects the
        # paragraph break font. Save the paragraph break font and restore it later.
        saved_paragraph_break_run_pr = (
            attrcollectionextension.clone(builder.current_paragraph.paragraph_break_run_pr)
            if (
                builder.is_at_end_of_paragraph
                or builder.current_paragraph.is_empty_or_contains_only_cross_annotation
            )
            else None
        )

        # Start building new font formatting upon the base font formatting.
        builder.set_font(self._HtmlReader__base_run_pr, True)

        # WORDSNET-12199 If style without CSS declarations was applied we should expand style's RunPr properties
        # to current RunPr.
        if style_resolver.style_without_declarations is not None:
            run_pr = builder.get_run_pr_copy()
            style_resolver.style_without_declarations.run_pr.expand_to(run_pr)
            builder.set_font(run_pr, False)

        # Apply CSS formatting.
        style_resolver.to_font(builder.font, builder.current_paragraph.paragraph_style)

        if style_resolver.element_display_state != HtmlElementDisplayState.Visible:
            builder.font.hidden = True

        # Revisions.
        insertion_revision = style_resolver.element_insertion_revision
        if insertion_revision is not None:
            builder.set_run_attr(revisionattr.InsertRevision, insertion_revision)
        deletion_revision = style_resolver.element_deletion_revision
        if deletion_revision is not None:
            builder.set_run_attr(revisionattr.DeleteRevision, deletion_revision)

        # CSS rules disallow text decoration on inline elements that are not text or whitespace.
        # However, we apply text decoration to that elements if the user explicitly asks us to do so.
        if not allowTextDecoration:
            builder.font.underline = Underline.None_
            builder.font.strike_through = False

        # WORDSNET-12924 Like MS Word, we enable kerning for text imported with the 'Heading 1' style.
        if (
            not self._HtmlReader__use_document_builder_formatting
            and not settings.ApplyFormattingAsMsWord
            and builder.paragraph_format.style_identifier == StyleIdentifier.Heading1
        ):
            builder.font.kerning = 18

        # If font formatting of the target document should not affect formatting of text imported from HTML,
        # collapse direct font formatting with default paragraph formatting and with formatting specified by
        # paragraph and font styles.
        if not self._HtmlReader__use_document_builder_formatting and not settings.ApplyFormattingAsMsWord:
            style_run_pr = builder.paragraph_format.style.get_expanded_run_pr(RunPrExpandFlags.DocumentDefaults)
            builder.font.style.expand_run_pr(style_run_pr, RunPrExpandFlags.Normal)
            uncollapsed_direct_run_pr = builder.get_run_pr_copy()

            collapsed_direct_run_pr = builder.get_run_pr_copy()
            collapsed_direct_run_pr.theme_color_inheritance_hack(style_run_pr)
            collapsed_direct_run_pr.collapse(style_run_pr, fontattr.Istd)

            # WORDSNET-21435 Toggle attributes are XORed across style levels, so the direct values of toggle
            # attributes are preserved in direct formatting when the text has a non-default character style.
            if collapsed_direct_run_pr.istd != styleindex.DefaultParagraphFont:
                for toggle_attribute in RunPr.ToggleAttributes:
                    attribute_value = uncollapsed_direct_run_pr.get_direct_attr(toggle_attribute)
                    if attribute_value is not None and not collapsed_direct_run_pr.contains_key(toggle_attribute):
                        collapsed_direct_run_pr.set_attr(toggle_attribute, attribute_value)

            builder.set_font(collapsed_direct_run_pr, False)

        # Preserve the paragraph break font if needed.
        if saved_paragraph_break_run_pr is not None:
            builder.current_paragraph.paragraph_break_run_pr = saved_paragraph_break_run_pr