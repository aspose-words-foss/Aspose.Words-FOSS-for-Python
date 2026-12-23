from __future__ import annotations
from aspose.words_foss.model.text.linespacing import LineSpacing
from aspose.words_foss.model.sections.sectionstart import SectionStart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import sectattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.encoding import StringBuilder
    from dotnet.globalization import CultureInfo
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.settings.measurementunits import MeasurementUnits
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.sections.sectpr import SectPr
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tabstop import TabStop
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    CultureInfo = _lazy_import(globals(), 'CultureInfo', 'dotnet.globalization', 'CultureInfo')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    MeasurementUnits = _lazy_import(globals(), 'MeasurementUnits', 'aspose.words_foss.model.settings.measurementunits', 'MeasurementUnits')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')


def concat_bool(sb: StringBuilder, pr: AttrCollection, key: int, name: str, notName: str) -> None:
    from aspose.words_foss.model.revisions import formatrevisiontext
    val = pr[key]
    if val is not None:
        formatrevisiontext.concat(sb, format_bool(bool(val), name, notName))


def format_alignment(alignment: ParagraphAlignment) -> str:
    if alignment == ParagraphAlignment.Left:
        return "Left"
    if alignment == ParagraphAlignment.Center:
        return "Centered"
    if alignment == ParagraphAlignment.Right:
        return "Right"
    return "?"


def format_bool(val: bool, name: str, notName: str) -> str:
    return name if val else notName


def format_indent(pr: AttrCollection, unit: MeasurementUnits) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext
    sb = StringBuilder()
    if pr.contains(paraattr.LeftIndent):
        left = pr[paraattr.LeftIndent] + pr.fetch_attr(paraattr.FirstLineIndent)
        text = formatrevisiontext.format_measurement_value(unit, left)
        formatrevisiontext.concat(sb, f"Left: {text}")
    if pr.contains(paraattr.RightIndent):
        text = formatrevisiontext.format_measurement_value(unit, pr[paraattr.RightIndent])
        formatrevisiontext.concat(sb, f"Right: {text}")
    if pr.contains(paraattr.FirstLineIndent):
        first_line = pr[paraattr.FirstLineIndent]
        if first_line != 0:
            kind = "First Line" if first_line > 0 else "Hanging"
            cm = NumberFormatting.double(twip_to_cm(abs(first_line)), None, CultureInfo.current_culture)
            formatrevisiontext.concat(sb, f"{kind}: {cm} cm")

    return sb.to_string()


def format_line_spacing(lineSpacing: LineSpacing) -> str:
    if lineSpacing.rule == LineSpacingRule.Multiple:
        if lineSpacing.value == 240:
            return "Single"
        if lineSpacing.value == 480:
            return "Double"
        lines = NumberFormatting.double(lineSpacing.value / 240.0, None, CultureInfo.current_culture)
        return f"{lines} lines"
    kind = "Exactly" if lineSpacing.rule == LineSpacingRule.Exactly else "At least"
    pt = NumberFormatting.double(lineSpacing.value / 20.0, None, CultureInfo.current_culture)
    return f"{kind} {pt} pt"


def format_number_style(numberStyle: NumberStyle) -> str:
    if numberStyle == NumberStyle.UppercaseRoman:
        return "I, II, III, ..."
    if numberStyle == NumberStyle.Arabic:
        return "1, 2, 3, ..."
    if numberStyle == NumberStyle.Bullet:
        return "Bullet"
    return ""


def format_numbering(pr: AttrCollection, doc: DocumentBase) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext
    list_id = pr[paraattr.ListId]
    list_level = pr.fetch_attr(paraattr.ListLevel)

    if list_id == 0:
        return "No bullets or numbering"

    lst = doc.lists.get_list_by_list_id(list_id)
    level = lst.list_levels[list_level]

    # FOSS: LayoutOptions/RevisionOptions removed; use the documented default (Centimeters).
    unit = MeasurementUnits.Centimeters

    align_at = (level.para_pr.fetch_attr(paraattr.LeftIndent)
                + level.para_pr.fetch_attr(paraattr.FirstLineIndent))

    sb = StringBuilder()
    sb.append(f"Numbered + Level: {list_level + 1} + ")
    sb.append(f"Numbering Style: {format_number_style(level.number_style)} + ")
    aligned = formatrevisiontext.format_measurement_value(unit, align_at)
    sb.append(f"Aligned at: {aligned} + ")
    tab_stops = level.para_pr.tab_stops
    if tab_stops is not None and tab_stops.count == 1:
        cm = NumberFormatting.double(twip_to_cm(tab_stops[0].position_twips), None, CultureInfo.current_culture)
        sb.append(f"Tab after: {cm} cm + ")
    left_indent = level.para_pr.fetch_attr(paraattr.LeftIndent)
    indent = formatrevisiontext.format_measurement_value(unit, left_indent)
    sb.append(f"Indent at: {indent}")

    return sb.to_string()


def format_para_border(pr: AttrCollection) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext
    sb = StringBuilder()

    between = pr[paraattr.BorderBetween]
    bar = pr[paraattr.BorderBar]

    formatrevisiontext.concat(sb, formatrevisiontext.format_border("Between", between))
    formatrevisiontext.concat(sb, formatrevisiontext.format_border("Bar", bar))

    left = pr[paraattr.BorderLeft]
    right = pr[paraattr.BorderRight]
    top = pr[paraattr.BorderTop]
    bottom = pr[paraattr.BorderBottom]

    if (left is not None
            and formatrevisiontext.are_equal(left, right)
            and formatrevisiontext.are_equal(left, top)
            and formatrevisiontext.are_equal(left, bottom)):
        formatrevisiontext.concat(sb, formatrevisiontext.format_border("Box", left))
    else:
        formatrevisiontext.concat(sb, formatrevisiontext.format_border("Top", top))
        formatrevisiontext.concat(sb, formatrevisiontext.format_border("Bottom", bottom))
        formatrevisiontext.concat(sb, formatrevisiontext.format_border("Left", left))
        formatrevisiontext.concat(sb, formatrevisiontext.format_border("Right", right))

    return sb.to_string()


def format_paragraph(pr: AttrCollection, doc: DocumentBase) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext
    # FOSS: LayoutOptions/RevisionOptions removed; use the documented default (Centimeters)
    # that master's doc.FetchDocument().LayoutOptions.RevisionOptions.MeasurementUnit defaulted to.
    unit = MeasurementUnits.Centimeters
    sb = StringBuilder()

    # Paragraph formatting
    if pr.contains(paraattr.Alignment):
        formatrevisiontext.concat(sb, format_alignment(pr[paraattr.Alignment]))

    indents = format_indent(pr, unit)
    if stringutil.has_chars(indents):
        formatrevisiontext.concat(sb, f"Indent: {indents}")

    if pr.contains(paraattr.ListId):
        formatrevisiontext.concat(sb, format_numbering(pr, doc))

    sb_temp = StringBuilder()
    if pr.contains(paraattr.TabStops):
        tab_stops = pr[paraattr.TabStops]
        for i in range(tab_stops.count):
            tab = tab_stops[i]
            formatrevisiontext.concat(sb_temp, format_tab_stop(tab, unit))
        if sb_temp.length > 0:
            formatrevisiontext.concat(sb, f"Tab stops: {sb_temp.to_string()}")

    sb_temp.length = 0
    if pr.contains(paraattr.SpaceBefore):
        before = pr[paraattr.SpaceBefore]
        before_pt = abs(before) // 20 if before >= 0 else -(abs(before) // 20)
        formatrevisiontext.concat(sb_temp, f"Before: {before_pt} pt")

    if pr.contains(paraattr.SpaceAfter):
        after = pr[paraattr.SpaceAfter]
        after_pt = abs(after) // 20 if after >= 0 else -(abs(after) // 20)
        formatrevisiontext.concat(sb_temp, f"After: {after_pt} pt")

    if sb_temp.length > 0:
        formatrevisiontext.concat(sb, f"Space {sb_temp.to_string()}")

    if pr.contains(paraattr.LineSpacing):
        formatrevisiontext.concat(
            sb, f"Line spacing: {format_line_spacing(pr[paraattr.LineSpacing])}")

    concat_bool(sb, pr, paraattr.AutoAdjustRightIndent,
                "Automatically adjust right indent when grid is defined",
                "Don't automatically adjust right indent when grid is defined")
    concat_bool(sb, pr, paraattr.NoSpaceBetweenSameStyle,
                "Don't add space between paragraphs of the same style",
                "Add space between paragraphs of the same style")
    concat_bool(sb, pr, paraattr.WidowControl,
                "Widow/orphan control",
                "No widow/orphan control")
    concat_bool(sb, pr, paraattr.PageBreakBefore,
                "Page break before",
                "No page break before")
    concat_bool(sb, pr, paraattr.KeepWithNext,
                "Keep with next",
                "Don't keep with next")
    concat_bool(sb, pr, paraattr.KeepTogether,
                "Keep lines together",
                "Don't keep lines together")
    concat_bool(sb, pr, paraattr.SuppressLineNumbers,
                "Suppress line numbers",
                "Don't suppress line numbers")
    concat_bool(sb, pr, paraattr.SuppressAutoHyphens,
                "Don't hyphenate",
                "Hyphenate")
    concat_bool(sb, pr, paraattr.FarEastLineBreakControl,
                "Use Asian rules to control first and last character",
                "Don't use Asian rules to control first and last character")
    concat_bool(sb, pr, paraattr.WordWrap,
                "Don't allow text to wrap in the middle of a word",
                "Allow text to wrap in the middle of a word")
    concat_bool(sb, pr, paraattr.HangingPunctuation,
                "Allow hanging punctuation",
                "Don't allow hanging punctuation")
    concat_bool(sb, pr, paraattr.AddSpaceBetweenFarEastAndAlpha,
                "Adjust space between Latin and Asian text",
                "Don't adjust space between Latin and Asian text")
    concat_bool(sb, pr, paraattr.AddSpaceBetweenFarEastAndDigit,
                "Adjust space between Asian text and numbers",
                "Don't adjust space between Asian text and numbers")
    concat_bool(sb, pr, paraattr.SnapToGrid,
                "Snap to grid",
                "Don't snap to grid")
    concat_bool(sb, pr, paraattr.MirrorIndents,
                "Don't swap indents on facing pages",
                "Not Don't swap indents on facing pages")
    concat_bool(sb, pr, paraattr.TopLinePunctuation,
                "Compress initial punctuation",
                "Don't compress initial punctuation")

    sb_temp.length = 0
    if (pr.contains(paraattr.BorderLeft)
            or pr.contains(paraattr.BorderRight)
            or pr.contains(paraattr.BorderTop)
            or pr.contains(paraattr.BorderBar)
            or pr.contains(paraattr.BorderBetween)
            or pr.contains(paraattr.BorderBottom)):
        formatrevisiontext.concat(sb_temp, format_para_border(pr))
    if sb_temp.length > 0:
        formatrevisiontext.concat(sb, f"Border: {sb_temp.to_string()}")

    if pr.contains(paraattr.Shading):
        formatrevisiontext.concat(
            sb, formatrevisiontext.format_shading(pr[paraattr.Shading]))

    return sb.to_string()


def format_section(revPr: SectPr) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext
    sb = StringBuilder()

    if revPr.contains(sectattr.LeftMargin):
        cm = NumberFormatting.double(twip_to_cm(revPr.left_margin), None, CultureInfo.current_culture)
        formatrevisiontext.concat(sb, f"Left: {cm} cm")

    if revPr.contains(sectattr.RightMargin):
        cm = NumberFormatting.double(twip_to_cm(revPr.right_margin), None, CultureInfo.current_culture)
        formatrevisiontext.concat(sb, f"Right: {cm} cm")

    if revPr.contains(sectattr.TopMargin):
        cm = NumberFormatting.double(twip_to_cm(revPr.top_margin), None, CultureInfo.current_culture)
        formatrevisiontext.concat(sb, f"Top: {cm} cm")

    if revPr.contains(sectattr.BottomMargin):
        cm = NumberFormatting.double(twip_to_cm(revPr.bottom_margin), None, CultureInfo.current_culture)
        formatrevisiontext.concat(sb, f"Bottom: {cm} cm")

    if revPr.contains(sectattr.PageWidth):
        cm = NumberFormatting.double(twip_to_cm(revPr.page_width), None, CultureInfo.current_culture)
        formatrevisiontext.concat(sb, f"Width: {cm} cm")

    if revPr.contains(sectattr.PageHeight):
        cm = NumberFormatting.double(twip_to_cm(revPr.page_height), None, CultureInfo.current_culture)
        formatrevisiontext.concat(sb, f"Height: {cm} cm")

    if revPr.contains(sectattr.ColumnsCount):
        formatrevisiontext.concat(sb, f"Number of columns: {revPr.columns_count}")

    if revPr.contains(sectattr.SectionStart):
        formatrevisiontext.concat(
            sb, f"Section start: {format_section_start(revPr.section_start)}")

    return sb.to_string()


def format_section_start(sectionStart: SectionStart) -> str:
    if sectionStart == SectionStart.NewPage:
        return "New page"
    if sectionStart == SectionStart.Continuous:
        return "Continuous"
    if sectionStart == SectionStart.EvenPage:
        return "Even page"
    if sectionStart == SectionStart.OddPage:
        return "Odd page"
    return ""


def format_tab_alignment(alignment: TabAlignment) -> str:
    if alignment == TabAlignment.Right:
        return "Right"
    if alignment == TabAlignment.List:
        return "List"
    return "Left"


def format_tab_stop(tab: TabStop, unit: MeasurementUnits) -> str:
    from aspose.words_foss.model.revisions import formatrevisiontext
    if tab.is_clear:
        text = formatrevisiontext.format_measurement_value(unit, tab.position_twips)
        return f"Not at {text}"
    text = formatrevisiontext.format_measurement_value(unit, tab.position_twips)
    return f"{text}, {format_tab_alignment(tab.alignment)}"


def twip_to_cm(value: int) -> float:
    return round(convertutilcore.twip_to_mm(value) / 10, 2)