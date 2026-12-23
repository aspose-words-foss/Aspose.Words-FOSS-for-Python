from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.model.text.linespacing import LineSpacing
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.text.complexfontname import ComplexFontName
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    ComplexFontName = _lazy_import(globals(), 'ComplexFontName', 'aspose.words_foss.model.text.complexfontname', 'ComplexFontName')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    LineStyle = _lazy_import(globals(), 'LineStyle', 'aspose.words_foss.model.borders.linestyle', 'LineStyle')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier


class FieldIndexFormatApplier_partial_part_1:
    @staticmethod
    def define_bulleted_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_attrs(format, 18)

        heading_style = (
            format.styles[StyleIdentifier.IndexHeading]
            .bold()
            .size(28)
            .name(ThemeFontCore.MajorHAnsi)
        )

        heading_style.para_pr.left_indent = 140
        heading_style.para_pr.space_before = 240
        heading_style.para_pr.space_after = 120

        return format

    @staticmethod
    def define_classic_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_attrs(format, 18)

        heading_style = (
            format.styles[StyleIdentifier.IndexHeading]
            .bold()
            .size(26)
            .name(ThemeFontCore.MinorHAnsi)
        )

        heading_style.para_pr.alignment = ParagraphAlignment.Center
        heading_style.para_pr.space_before = 240
        heading_style.para_pr.space_after = 120

        return format

    @staticmethod
    def define_common_attrs(format: FieldIndexFormatApplier.FieldIndexFormatDefinition, fontSize: int) -> None:
        FieldIndexFormatApplier_partial_part_1.define_common_run_pr_attrs(format, fontSize)
        FieldIndexFormatApplier_partial_part_1.define_common_para_pr_attrs(format)

    @staticmethod
    def define_common_para_pr_attrs(format: FieldIndexFormatApplier.FieldIndexFormatDefinition) -> None:
        format.set_entries_para_pr(paraattr.FirstLineIndent, -220)
        format.set_entries_para_pr(paraattr.SpaceAfter, 0)

        format.styles[StyleIdentifier.Index1].para_pr.left_indent = 220
        format.styles[StyleIdentifier.Index2].para_pr.left_indent = 440
        format.styles[StyleIdentifier.Index3].para_pr.left_indent = 660
        format.styles[StyleIdentifier.Index4].para_pr.left_indent = 880
        format.styles[StyleIdentifier.Index5].para_pr.left_indent = 1100
        format.styles[StyleIdentifier.Index6].para_pr.left_indent = 1320
        format.styles[StyleIdentifier.Index7].para_pr.left_indent = 1540
        format.styles[StyleIdentifier.Index8].para_pr.left_indent = 1760
        format.styles[StyleIdentifier.Index9].para_pr.left_indent = 1980

    @staticmethod
    def define_common_run_pr_attrs(format: FieldIndexFormatApplier.FieldIndexFormatDefinition, fontSize: int) -> None:
        format.set_entries_run_pr(fontattr.Size, fontSize)
        format.set_entries_run_pr(fontattr.SizeBi, fontSize)
        format.set_entries_run_pr(fontattr.NameAscii, ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi))
        format.set_entries_run_pr(fontattr.NameOther, ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi))
        format.set_entries_run_pr(fontattr.NameBi, ComplexFontName.from_theme(ThemeFontCore.MinorHAnsi))

    @staticmethod
    def define_fancy_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_attrs(format, 18)

        heading_style = (
            format.styles[StyleIdentifier.IndexHeading]
            .bold()
            .name(ThemeFontCore.MajorHAnsi)
        )

        heading_style.para_pr.alignment = ParagraphAlignment.Center
        heading_style.para_pr.space_before = 240
        heading_style.para_pr.space_after = 120

        border = Border()
        border.line_style = LineStyle.Double
        border.line_width = 0.75
        border.shadow = True
        heading_style.para_pr.border_top = border
        heading_style.para_pr.border_right = border
        heading_style.para_pr.border_bottom = border
        heading_style.para_pr.border_left = border

        return format

    @staticmethod
    def define_formal_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_attrs(format, 20)

        heading_style = (
            format.styles[StyleIdentifier.IndexHeading]
            .bold()
            .italic()
            .size(20)
            .name(ThemeFontCore.MinorHAnsi)
        )

        heading_style.para_pr.space_before = 120
        heading_style.para_pr.space_after = 120

        return format

    @staticmethod
    def define_modern_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_attrs(format, 18)

        heading_style = (
            format.styles[StyleIdentifier.IndexHeading]
            .bold()
            .italic()
            .size(26)
            .name(ThemeFontCore.MinorHAnsi)
        )

        heading_style.para_pr.space_before = 360
        heading_style.para_pr.space_after = 240

        border = Border()
        border.line_style = LineStyle.Single
        border.line_width = 1.5
        heading_style.para_pr.border_top = border

        return format

    @staticmethod
    def define_simple_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_attrs(format, 20)

        heading_style = (
            format.styles[StyleIdentifier.IndexHeading]
            .size(20)
            .name(ThemeFontCore.MinorHAnsi)
        )

        heading_style.para_pr.space_after = 0

        return format

    @staticmethod
    def define_template_format() -> FieldIndexFormatApplier.FieldIndexFormatDefinition:
        from aspose.words_foss.model.fields.fields.indexandtables.index.fieldindexformatapplier import FieldIndexFormatApplier

        format = FieldIndexFormatApplier.FieldIndexFormatDefinition()

        FieldIndexFormatApplier_partial_part_1.define_common_para_pr_attrs(format)

        format.set_entries_para_pr(paraattr.LineSpacing, LineSpacing(240, LineSpacingRule.Multiple))

        heading_style = format.styles[StyleIdentifier.IndexHeading].bold()
        heading_style.run_pr.complex_name_ascii = ComplexFontName.from_theme(ThemeFontCore.MajorHAnsi)
        heading_style.run_pr.complex_name_far_east = ComplexFontName.from_theme(ThemeFontCore.MajorEastAsia)
        heading_style.run_pr.complex_name_other = ComplexFontName.from_theme(ThemeFontCore.MajorHAnsi)
        heading_style.run_pr.complex_name_bi = ComplexFontName.from_theme(ThemeFontCore.MajorBidi)

        return format