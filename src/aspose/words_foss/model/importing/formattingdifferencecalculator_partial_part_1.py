from __future__ import annotations
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.text import inlinehelper
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')


class FormattingDifferenceCalculator_partial_part_1:
    def get_dst_istd(self, srcPara: Paragraph) -> int:

        # First check already imported styles.
        dst_istd = self._FormattingDifferenceCalculator__context.imported_istds[srcPara.para_pr.istd]
        if not IntToIntDictionary.is_null_substitute(dst_istd):
            return dst_istd

        # Then check originally existed in destination document styles.
        dst_style_match = self._FormattingDifferenceCalculator__context.dst_styles.find_locale_independent_match(srcPara.paragraph_style)
        if dst_style_match is not None:
            return dst_style_match.istd

        # The style should be either imported already, or exist in a destination
        # document originally. The almost impossible case is handled by returning 0.
        return 0

    def import_or_create_style(self, srcStyle: Style) -> Style:
        dst_style = self._FormattingDifferenceCalculator__context.dst_styles.get_by_name(srcStyle.name, False)
        if dst_style is not None:
            return dst_style

        if srcStyle.built_in:
            dst_styles = self._FormattingDifferenceCalculator__context.dst_styles

            existing_style = dst_styles.find_locale_independent_match(srcStyle)
            if existing_style is not None:
                return existing_style

            built_in_style = dst_styles.built_in_styles.get_by_sti(srcStyle.style_identifier, False)
            return dst_styles.add_copy(built_in_style)

        return self._FormattingDifferenceCalculator__context.dst_styles.import_style(srcStyle)

    def import_parent_table_style(self, srcPara: Paragraph) -> Style:
        src_table_style = inlinehelper.get_table_style(srcPara)
        if src_table_style is None:
            return None
        return self._FormattingDifferenceCalculator__context.dst_styles.import_style(
            self._FormattingDifferenceCalculator__context, src_table_style
        )

    @property
    def is_in_hyperlink(self) -> bool:
        count = self._FormattingDifferenceCalculator__fields_count.get(FieldType.FieldHyperlink, 0)

        return count > 0

    @property
    def is_in_toc(self) -> bool:
        count = self._FormattingDifferenceCalculator__fields_count.get(FieldType.FieldTOC, 0)

        return count > 0