from __future__ import annotations
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts import fontutil
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.revisions.formatrevision import FormatRevision
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_paragraph
    from aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1 import format_section
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.text.runverticalalignment import RunVerticalAlignment
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.themes.theme import Theme
    from aspose.words_foss.model.drawing.core.dml.themes.themefontcore import ThemeFontCore
else:
    fontutil = _lazy_import(globals(), 'fontutil', 'aspose.foundation.fonts', 'fontutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    format_paragraph = _lazy_import(globals(), 'format_paragraph', 'aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1', 'format_paragraph')
    format_section = _lazy_import(globals(), 'format_section', 'aspose.words_foss.model.revisions.formatrevisiontext_partial_part_1', 'format_section')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    RunVerticalAlignment = _lazy_import(globals(), 'RunVerticalAlignment', 'aspose.words_foss.model.text.runverticalalignment', 'RunVerticalAlignment')
    SectPr = _lazy_import(globals(), 'SectPr', 'aspose.words_foss.model.sections.sectpr', 'SectPr')
    ThemeFontCore = _lazy_import(globals(), 'ThemeFontCore', 'aspose.words_foss.model.drawing.core.dml.themes.themefontcore', 'ThemeFontCore')


def concat_bool_ex(sb: StringBuilder, pr: AttrCollection, key: int, name: str) -> None:
    from aspose.words_foss.model.revisions import formatrevisiontext

    val = pr[key]
    if val is not None:
        formatrevisiontext.concat(sb, format_bool_ex(val, name))


def concat_property_name(sb: StringBuilder, pr: AttrCollection, key: int, name: str) -> None:
    from aspose.words_foss.model.revisions import formatrevisiontext

    if pr.contains(key):
        formatrevisiontext.concat(sb, name)


def format_bool_ex(val: AttrBoolEx, name: str) -> str:
    return name if val.to_bool() else f"Not {name}"


def format_font(pr: AttrCollection, doc: DocumentBase) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext

    sb = StringBuilder()
    sb_temp = StringBuilder()

    if pr.contains(fontattr.NameAscii):
        office_font = pr[fontattr.NameAscii]

        theme = doc.get_theme_internal()
        font_name = office_font.resolve(theme)
        if office_font.is_theme_font:
            if (office_font.theme_font_core & ThemeFontCore.GroupMask) == ThemeFontCore.Major:
                font_name = f"+Headings ({font_name})"
            else:
                font_name = f"+Body ({font_name})"

        # See "Test24237GroupText" for details.
        current_other_font = get_other_font_name(pr, theme)
        default_other_font_name = get_other_font_name(doc.styles.default_run_pr, theme)

        if (
            pr.contains(fontattr.NameBi)
            or current_other_font == default_other_font_name
            or fontutil.font_substitutes_cache()[font_name] == default_other_font_name
        ):
            font_name = f"(Default) {font_name}"

        formatrevisiontext.concat(sb_temp, font_name)

    if pr.contains(fontattr.Size):
        size = int(pr[fontattr.Size])
        half = abs(size) // 2
        formatrevisiontext.concat(sb_temp, f"{half if size >= 0 else -half} pt")

    concat_bool_ex(sb_temp, pr, fontattr.Bold, "Bold")
    concat_bool_ex(sb_temp, pr, fontattr.Italic, "Italic")

    if sb_temp.length > 0:
        formatrevisiontext.concat(sb, f"Font: {sb_temp.to_string()}")

    if pr.contains(fontattr.Underline):
        formatrevisiontext.concat(sb, format_underline(pr[fontattr.Underline]))

    if pr.contains(fontattr.UnderlineColor):
        underline_color = formatrevisiontext.format_color(
            pr[fontattr.UnderlineColor], pr[fontattr.UnderlineThemeColor]
        )
        formatrevisiontext.concat(sb, f"Underline color: {underline_color}")

    if pr.contains(fontattr.Color):
        font_color = formatrevisiontext.format_color(
            pr[fontattr.Color], pr[fontattr.ThemeColor]
        )
        formatrevisiontext.concat(sb, f"Font color: {font_color}")

    # Complex script.
    sb_temp.length = 0
    if pr.contains(fontattr.NameBi):
        office_font = pr[fontattr.NameBi]
        font_name = office_font.resolve(doc.get_theme_internal())
        if office_font.is_theme_font:
            if (office_font.theme_font_core & ThemeFontCore.GroupMask) == ThemeFontCore.Major:
                font_name = f"+Headings ({font_name})"
            else:
                font_name = f"+Body ({font_name})"

        formatrevisiontext.concat(sb_temp, font_name)

    if pr.contains(fontattr.SizeBi):
        size_bi = int(pr[fontattr.SizeBi])
        half_bi = abs(size_bi) // 2
        formatrevisiontext.concat(sb_temp, f"{half_bi if size_bi >= 0 else -half_bi} pt")

    concat_bool_ex(sb_temp, pr, fontattr.BoldBi, "Bold")
    concat_bool_ex(sb_temp, pr, fontattr.ItalicBi, "Italic")

    if sb_temp.length > 0:
        formatrevisiontext.concat(sb, f"Complex Script Font: {sb_temp.to_string()}")

    concat_bool_ex(sb, pr, fontattr.StrikeThrough, "Strikethrough")
    concat_bool_ex(sb, pr, fontattr.DoubleStrikeThrough, "Double strikethrough")

    if pr.contains(fontattr.VerticalAlignment):
        formatrevisiontext.concat(
            sb, format_vertical_alignment(pr[fontattr.VerticalAlignment])
        )

    concat_bool_ex(sb, pr, fontattr.SmallCaps, "Small caps")

    if pr.contains(fontattr.Scaling):
        formatrevisiontext.concat(sb, f"Character scale: {int(pr[fontattr.Scaling])}%")

    if pr.contains(fontattr.Spacing):
        spacing = int(pr[fontattr.Spacing])
        spacing_pt = abs(spacing) // 20
        formatrevisiontext.concat(
            sb, f"Expanded by {spacing_pt if spacing >= 0 else -spacing_pt} pt"
        )

    if pr.contains(fontattr.Position):
        position = int(pr[fontattr.Position])
        raised_pt = abs(position) // 2
        formatrevisiontext.concat(
            sb, f"Raised by {raised_pt if position >= 0 else -raised_pt} pt"
        )

    if pr.contains(fontattr.Kerning):
        kerning = int(pr[fontattr.Kerning])
        kern_pt = abs(kerning) // 2
        formatrevisiontext.concat(
            sb, f"Kern at {kern_pt if kerning >= 0 else -kern_pt} pt"
        )

    if pr.contains(fontattr.Border):
        border = formatrevisiontext.format_border("", pr[fontattr.Border])
        formatrevisiontext.concat(sb, f"Border: {border}")

    concat_property_name(sb, pr, fontattr.HighlightColor, "Highlight")

    # Text effects.
    sb_effects = StringBuilder()
    concat_property_name(sb_effects, pr, fontattr.EffectOutline, "Outline")
    concat_property_name(sb_effects, pr, fontattr.EffectGlow, "Glow")
    concat_property_name(sb_effects, pr, fontattr.EffectReflection, "Reflection")
    concat_property_name(sb_effects, pr, fontattr.EffectFill, "Fill")
    concat_property_name(sb_effects, pr, fontattr.EffectProps3D, "Bevel")
    if sb_effects.length > 0:
        formatrevisiontext.concat(sb, f"Text {sb_effects.to_string()}")

    # Locale
    if pr.contains(fontattr.LocaleId):
        locale_id = int(pr[fontattr.LocaleId])

        culture_info = get_culture_info_safe(locale_id)

        if culture_info is not None:
            formatrevisiontext.concat(sb, culture_info.display_name)

    return sb.to_string()


def format_underline(underline: Underline) -> str:
    if underline == Underline.Single:
        return "Underline"
    if underline == Underline.Double:
        return "Double underline"
    if underline == Underline.Dash:
        return "Dashed underline"
    if underline == Underline.Thick:
        return "Thick underline"
    if underline == Underline.Dotted:
        return "Dotted underline"
    if underline == Underline.DotDash:
        return "Dot-dash underline"
    if underline == Underline.DotDotDash:
        return "Dot-dot-dash underline"
    if underline == Underline.Wavy:
        return "Wave underline"
    if underline == Underline.WavyDouble:
        return "Wave double underline"
    return ""


def format_vertical_alignment(vertAlignment: RunVerticalAlignment) -> str:
    if vertAlignment == RunVerticalAlignment.Subscript:
        return "Subscript"
    if vertAlignment == RunVerticalAlignment.Superscript:
        return "Superscript"
    if vertAlignment == RunVerticalAlignment.Baseline:
        return "Baseline"
    return ""


def get_culture_info_safe(localeId: int) -> CultureInfo:
    culture_info = None
    try:
        culture_info = CultureInfo(localeId, False)
    except Exception:
        pass

    return culture_info


def get_other_font_name(attrs: AttrCollection, theme: Theme) -> str:
    if not attrs.contains(fontattr.NameOther):
        return None

    font_name_complex = attrs[fontattr.NameOther]
    font_name = (
        font_name_complex.resolve(theme)
        if font_name_complex.is_theme_font
        else font_name_complex.name
    )

    return font_name


def get_text(revision: FormatRevision, doc: DocumentBase) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext

    sb = StringBuilder()
    pr = revision.rev_pr

    if pr.contains(paraattr.Istd):
        style = doc.styles.get_by_istd(int(pr[paraattr.Istd]), False)
        formatrevisiontext.concat(sb, style.name)

    # Font.
    formatrevisiontext.concat(sb, format_font(pr, doc))

    # Paragraph formatting.
    formatrevisiontext.concat(sb, format_paragraph(pr, doc))

    # Section formatting.
    rev_sect_pr = pr if isinstance(pr, SectPr) else None
    if rev_sect_pr is not None:
        formatrevisiontext.concat(sb, format_section(rev_sect_pr))

    return sb.to_string()