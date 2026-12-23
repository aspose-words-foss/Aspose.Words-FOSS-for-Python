from __future__ import annotations
from aspose.words_foss.model.text.baselinealignment import BaselineAlignment
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.text.textboxtightwrap import TextboxTightWrap
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.dropcapposition import DropCapPosition
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.text.linespacingrule import LineSpacingRule
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    DropCapPosition = _lazy_import(globals(), 'DropCapPosition', 'aspose.words_foss.model.text.dropcapposition', 'DropCapPosition')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    LineSpacingRule = _lazy_import(globals(), 'LineSpacingRule', 'aspose.words_foss.model.text.linespacingrule', 'LineSpacingRule')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


def baseline_alignment_to_xml(value: BaselineAlignment) -> str:
    if value == BaselineAlignment.Top:
        return "top"
    if value == BaselineAlignment.Center:
        return "center"
    if value == BaselineAlignment.Baseline:
        return "baseline"
    if value == BaselineAlignment.Bottom:
        return "bottom"
    if value == BaselineAlignment.Auto:
        return "auto"
    return ""


def drop_cap_position_to_xml(value: DropCapPosition) -> str:
    if value == DropCapPosition.None_:
        return "none"
    if value == DropCapPosition.Normal:
        return "drop"
    if value == DropCapPosition.Margin:
        return "margin"
    return ""


def height_rule_to_xml(value: HeightRule, isDocx: bool) -> str:
    if value == HeightRule.Auto:
        return "auto"
    if value == HeightRule.Exactly:
        return "exact"
    if value == HeightRule.AtLeast:
        return "atLeast" if isDocx else "at-least"
    return ""


def horizontal_alignment_to_xml(value: HorizontalAlignment) -> str:
    if value == HorizontalAlignment.Left:
        return "left"
    if value == HorizontalAlignment.Center:
        return "center"
    if value == HorizontalAlignment.Right:
        return "right"
    if value == HorizontalAlignment.Inside:
        return "inside"
    if value == HorizontalAlignment.Outside:
        return "outside"
    return ""


def line_spacing_rule_to_xml(value: LineSpacingRule, isDocx: bool) -> str:
    if value == LineSpacingRule.Multiple:
        return "auto"
    if value == LineSpacingRule.Exactly:
        return "exact"
    if value == LineSpacingRule.AtLeast:
        return "atLeast" if isDocx else "at-least"
    return ""


def paragraph_alignment_to_xml(value: ParagraphAlignment, isDocx: bool, compliance: OoxmlComplianceCore) -> str:
    isIsoStrict = isDocx and (compliance == OoxmlComplianceCore.IsoStrict)

    if value == ParagraphAlignment.Left:
        return "start" if isIsoStrict else "left"
    if value == ParagraphAlignment.Center:
        return "center"
    if value == ParagraphAlignment.Right:
        return "end" if isIsoStrict else "right"
    if value == ParagraphAlignment.Justify:
        return "both"
    if value == ParagraphAlignment.Distributed:
        return "distribute"
    # WORDSNET-4870 Arabic alignment roundtrip support.
    if value == ParagraphAlignment.ArabicLowKashida:
        return "lowKashida" if isDocx else "low-kashida"
    if value == ParagraphAlignment.ArabicMediumKashida:
        return "mediumKashida" if isDocx else "medium-kashida"
    if value == ParagraphAlignment.ArabicHighKashida:
        return "highKashida" if isDocx else "high-kashida"
    if value == ParagraphAlignment.ThaiDistributed:
        return "thaiDistribute" if isDocx else "thai-distribute"
    return ""


def relative_horizontal_position_to_xml(value: RelativeHorizontalPosition) -> str:
    if value == RelativeHorizontalPosition.Column:
        return "text"
    if value == RelativeHorizontalPosition.Margin:
        return "margin"
    if value == RelativeHorizontalPosition.Page:
        return "page"
    return ""


def relative_vertical_position_to_xml(value: RelativeVerticalPosition) -> str:
    if value == RelativeVerticalPosition.Paragraph:
        return "text"
    if value == RelativeVerticalPosition.Margin:
        return "margin"
    if value == RelativeVerticalPosition.Page:
        return "page"
    return ""


def tab_alignment_to_xml(value: TabAlignment, isDocx: bool, isIsoStrict: bool) -> str:
    if value == TabAlignment.Clear:
        return "clear"
    if value == TabAlignment.Left:
        return "start" if (isDocx and isIsoStrict) else "left"
    if value == TabAlignment.Center:
        return "center"
    if value == TabAlignment.Right:
        return "end" if (isDocx and isIsoStrict) else "right"
    if value == TabAlignment.Decimal:
        return "decimal"
    if value == TabAlignment.Bar:
        return "bar"
    if value == TabAlignment.List:
        return "num" if isDocx else "list"
    return ""


def tab_leader_to_xml(value: TabLeader, isDocx: bool) -> str:
    if value == TabLeader.None_:
        return "none"
    if value == TabLeader.Dots:
        return "dot"
    if value == TabLeader.Dashes:
        return "hyphen"
    if value == TabLeader.Line:
        return "underscore"
    if value == TabLeader.Heavy:
        return "heavy"
    if value == TabLeader.MiddleDot:
        return "middleDot" if isDocx else "middle-dot"
    return ""


def text_frame_wrap_type_to_xml(value: WrapType, isDocx: bool) -> str:
    if value == WrapType.Inline:
        return "auto"
    if value == WrapType.TopBottom:
        return "notBeside" if isDocx else "not-beside"
    if value == WrapType.Square:
        return "around"
    if value == WrapType.Tight:
        return "tight"
    if value == WrapType.Through:
        return "through"
    if value == WrapType.None_:
        return "none"
    return ""


def textbox_tight_wrap_to_xml(value: TextboxTightWrap) -> str:
    if value == TextboxTightWrap.AllLines:
        return "allLines"
    if value == TextboxTightWrap.FirstAndLastLine:
        return "firstAndLastLine"
    if value == TextboxTightWrap.FirstLineOnly:
        return "firstLineOnly"
    if value == TextboxTightWrap.LastLineOnly:
        return "lastLineOnly"
    if value == TextboxTightWrap.None_:
        return "none"
    return ""


def vertical_alignment_to_xml(value: VerticalAlignment) -> str:
    if value == VerticalAlignment.Inline:
        return "inline"
    if value == VerticalAlignment.Top:
        return "top"
    if value == VerticalAlignment.Center:
        return "center"
    if value == VerticalAlignment.Bottom:
        return "bottom"
    if value == VerticalAlignment.Inside:
        return "inside"
    if value == VerticalAlignment.Outside:
        return "outside"
    return ""


def xml_to_baseline_alignment(value: str) -> BaselineAlignment:
    if value == "top":
        return BaselineAlignment.Top
    if value == "center":
        return BaselineAlignment.Center
    if value == "baseline":
        return BaselineAlignment.Baseline
    if value == "bottom":
        return BaselineAlignment.Bottom
    if value == "auto":
        return BaselineAlignment.Auto
    return BaselineAlignment.Auto


def xml_to_drop_cap_position(value: str) -> DropCapPosition:
    if value == "none":
        return DropCapPosition.None_
    if value == "drop":
        return DropCapPosition.Normal
    if value == "margin":
        return DropCapPosition.Margin
    return DropCapPosition.None_


def xml_to_height_rule(value: str) -> HeightRule:
    if value == "auto":
        return HeightRule.Auto
    if value == "exact":
        return HeightRule.Exactly
    if value == "atLeast":
        return HeightRule.AtLeast
    if value == "at-least":  # WML
        return HeightRule.AtLeast
    return HeightRule.Auto


def xml_to_horizontal_alignment(value: str) -> HorizontalAlignment:
    if value == "left":
        return HorizontalAlignment.Left
    if value == "center":
        return HorizontalAlignment.Center
    if value == "right":
        return HorizontalAlignment.Right
    if value == "inside":
        return HorizontalAlignment.Inside
    if value == "outside":
        return HorizontalAlignment.Outside
    return HorizontalAlignment.None_


def xml_to_line_spacing_rule(value: str) -> LineSpacingRule:
    if value == "auto":
        return LineSpacingRule.Multiple
    if value == "exact":
        return LineSpacingRule.Exactly
    if value == "atLeast":
        return LineSpacingRule.AtLeast
    if value == "at-least":  # WML
        return LineSpacingRule.AtLeast
    return LineSpacingRule.AtLeast


def xml_to_paragraph_alignment(value: str, cInfo: OoxmlComplianceInfo) -> ParagraphAlignment:
    if value == "start":
        cInfo.mark_as_iso_transitional()
        return ParagraphAlignment.Left
    if value == "left":
        return ParagraphAlignment.Left
    if value == "center":
        return ParagraphAlignment.Center
    if value == "right":
        return ParagraphAlignment.Right
    if value == "end":
        cInfo.mark_as_iso_transitional()
        return ParagraphAlignment.Right
    if value == "both":
        return ParagraphAlignment.Justify
    if value == "distribute":
        return ParagraphAlignment.Distributed
    # WORDSNET-4870 Arabic alignment roundtrip support. See TestJira4870 for details.
    if value in ("lowKashida", "low-kashida"):
        return ParagraphAlignment.ArabicLowKashida
    if value in ("mediumKashida", "medium-kashida"):
        return ParagraphAlignment.ArabicMediumKashida
    if value in ("highKashida", "high-kashida"):
        return ParagraphAlignment.ArabicHighKashida
    if value in ("thaiDistribute", "thai-distribute"):
        return ParagraphAlignment.ThaiDistributed
    return ParagraphAlignment.Left


def xml_to_relative_horizontal_position(value: str) -> RelativeHorizontalPosition:
    if value == "text":
        return RelativeHorizontalPosition.Column
    if value == "margin":
        return RelativeHorizontalPosition.Margin
    if value == "page":
        return RelativeHorizontalPosition.Page
    return RelativeHorizontalPosition.Default


def xml_to_relative_vertical_position(value: str) -> RelativeVerticalPosition:
    if value == "text":
        return RelativeVerticalPosition.Paragraph
    if value == "margin":
        return RelativeVerticalPosition.Margin
    if value == "page":
        return RelativeVerticalPosition.Page
    return RelativeVerticalPosition.TableDefault


def xml_to_tab_alignment(value: str, complianceInfo: OoxmlComplianceInfo) -> TabAlignment:
    if value == "clear":
        return TabAlignment.Clear
    if value in ("left", "l"):  # DML
        return TabAlignment.Left
    if value == "start":
        if complianceInfo is not None:
            complianceInfo.mark_as_iso_transitional()
        return TabAlignment.Left
    if value in ("center", "ctr"):  # DML
        return TabAlignment.Center
    if value in ("right", "r"):  # DML
        return TabAlignment.Right
    if value == "end":
        if complianceInfo is not None:
            complianceInfo.mark_as_iso_transitional()
        return TabAlignment.Right
    if value in ("decimal", "dec"):  # DML
        return TabAlignment.Decimal
    if value == "bar":
        return TabAlignment.Bar
    if value == "num":
        return TabAlignment.List
    if value == "list":  # WML
        return TabAlignment.List
    return TabAlignment.Clear


def xml_to_tab_leader(value: str) -> TabLeader:
    if value == "none":
        return TabLeader.None_
    if value == "dot":
        return TabLeader.Dots
    if value == "hyphen":
        return TabLeader.Dashes
    if value == "underscore":
        return TabLeader.Line
    if value == "heavy":
        return TabLeader.Heavy
    if value == "middleDot":
        return TabLeader.MiddleDot
    if value == "middle-dot":  # WML
        return TabLeader.MiddleDot
    return TabLeader.None_


def xml_to_text_frame_wrap_type(value: str) -> WrapType:
    if value == "auto":  # This is arguable. Some claim that this should mean "around".
        return WrapType.Inline
    if value in ("notBeside", "not-beside"):  # WML
        return WrapType.TopBottom
    if value == "around":
        return WrapType.Square
    if value == "tight":
        return WrapType.Tight
    if value == "through":
        return WrapType.Through
    if value == "none":
        return WrapType.None_
    return WrapType.None_


def xml_to_textbox_tight_wrap(value: str) -> TextboxTightWrap:
    if value == "allLines":
        return TextboxTightWrap.AllLines
    if value == "firstAndLastLine":
        return TextboxTightWrap.FirstAndLastLine
    if value == "firstLineOnly":
        return TextboxTightWrap.FirstLineOnly
    if value == "lastLineOnly":
        return TextboxTightWrap.LastLineOnly
    if value == "none":
        return TextboxTightWrap.None_
    return TextboxTightWrap.Default


def xml_to_vertical_alignment(value: str) -> VerticalAlignment:
    if value == "inline":
        return VerticalAlignment.Inline
    if value == "top":
        return VerticalAlignment.Top
    if value == "center":
        return VerticalAlignment.Center
    if value == "bottom":
        return VerticalAlignment.Bottom
    if value == "inside":
        return VerticalAlignment.Inside
    if value == "outside":
        return VerticalAlignment.Outside
    return VerticalAlignment.None_