from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    RunPrExpandFlags = _lazy_import(globals(), 'RunPrExpandFlags', 'aspose.words_foss.model.formatting.runprexpandflags', 'RunPrExpandFlags')


class Style_partial_part_5:
    def expand_run_pr(self, dstRunPr: RunPr, flags: RunPrExpandFlags) -> None:
        base_style = self.get_base_style()

        if base_style is not None and self.is_inherit_run_and_para_formatting:
            base_style.expand_run_pr(dstRunPr, flags & ~RunPrExpandFlags.NoDirectFormatting)
        else:
            # If we are at top of style hierarchy then expand defaults if needed.
            self.expand_run_pr_defaults(dstRunPr, flags)

        # WORDSNET-10695 Word ignores any formatting in "Default Paragraph Font" style.
        if self.style_identifier == StyleIdentifier.DefaultParagraphFont:
            # AM. Since this style has no base style we can return immediately.
            # To avoid many affected golds lets copy Istd attribute which can be present.
            self._Style__run_pr.mirror_to(dstRunPr, fontattr.Istd)
        else:
            source_run_pr = self._Style__run_pr.get_source_run_pr(flags)

            # AM. This code might look strange but the reason is that we should not inherit
            # category hint from styles (see WORDSNET-16263) except the case when global defaults are
            # expanded which is needed for document comparison feature.
            # I don't want to make any side effects by deleting attribute directly from style in this method
            # so one extra clone is needed. This case is rare and I think it's acceptable solution.
            if source_run_pr.contains(fontattr.CharacterCategoryHint):
                source_run_pr = attrcollectionextension.clone(source_run_pr)
                source_run_pr.remove(fontattr.CharacterCategoryHint)

            source_run_pr.theme_color_inheritance_hack(dstRunPr)

            # Sometimes we shouldn't expand font size from the 'Normal' style.
            # See InlineHelper.IsIgnoreParaStyleFontSize() for details.
            if self._Style__sti == StyleIdentifier.Normal and (flags & RunPrExpandFlags.IgnoreNormalFontSize) != 0:
                source_run_pr = attrcollectionextension.clone(source_run_pr)

                # WORDSNET-16374 Word does not ignore font size specified in the "Normal" style, when actual attributes
                # contain size equals to 10 pt.
                if source_run_pr.size == 24 and dstRunPr.size != 20:
                    source_run_pr.remove(fontattr.Size)
                if source_run_pr.size_bi == 24 and dstRunPr.size_bi != 20:
                    source_run_pr.remove(fontattr.SizeBi)

            # Formatting specified in this style override formatting specified in the base styles.
            if (flags & RunPrExpandFlags.NoDirectFormatting) == 0:
                source_run_pr.expand_to(dstRunPr)

    def expand_run_pr_defaults(self, dstRunPr: RunPr, flags: RunPrExpandFlags) -> None:
        from aspose.words_foss.model.styles.style import Style

        is_global = (flags & RunPrExpandFlags.GlobalDefaults) != 0
        document_wide = (flags & RunPrExpandFlags.DocumentDefaults) != 0

        run_pr = self.styles.default_run_pr if document_wide else Style._Style__empty_run_pr

        run_pr.expand_to(dstRunPr, is_global)

    def get_expanded_run_pr(self, flags: RunPrExpandFlags) -> RunPr:
        dst_run_pr = RunPr()
        self.expand_run_pr(dst_run_pr, flags)
        return dst_run_pr