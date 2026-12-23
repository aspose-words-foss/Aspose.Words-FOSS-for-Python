from __future__ import annotations
from typing import overload

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.settings.stylepanesortmethod import StylePaneSortMethod
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.styles.tablestyleoverridetype import TableStyleOverrideType
    from aspose.words_foss.model.text.textorientation import TextOrientation
    from aspose.words_foss.model.borders.textureindex import TextureIndex
else:
    DocPr = _lazy_import(globals(), 'DocPr', 'aspose.words_foss.model.settings.docpr', 'DocPr')
    TableStyleOverrideType = _lazy_import(globals(), 'TableStyleOverrideType', 'aspose.words_foss.model.styles.tablestyleoverridetype', 'TableStyleOverrideType')
    TextOrientation = _lazy_import(globals(), 'TextOrientation', 'aspose.words_foss.model.text.textorientation', 'TextOrientation')
    TextureIndex = _lazy_import(globals(), 'TextureIndex', 'aspose.words_foss.model.borders.textureindex', 'TextureIndex')


def int_to_style_pane_sort_method(value: int) -> StylePaneSortMethod:
    if value == DocPr.StylePaneSortMethodNames:
        return StylePaneSortMethod.Name
    if value == DocPr.StylePaneSortMethodDefault:
        return StylePaneSortMethod.Default
    if value == DocPr.StylePaneSortMethodFont:
        return StylePaneSortMethod.Font
    if value == DocPr.StylePaneSortMethodStyle:
        return StylePaneSortMethod.BasedOn
    if value == DocPr.StylePaneSortMethodType:
        return StylePaneSortMethod.StyleType
    return StylePaneSortMethod.Default


def relative_vertical_position_to_xml(value: RelativeVerticalPosition) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__relative_vertical_position_map.get_value(int(value), "")


def style_pane_sort_method_to_int(value: StylePaneSortMethod) -> int:
    if value == StylePaneSortMethod.Name:
        return DocPr.StylePaneSortMethodNames
    if value == StylePaneSortMethod.Font:
        return DocPr.StylePaneSortMethodFont
    if value == StylePaneSortMethod.BasedOn:
        return DocPr.StylePaneSortMethodStyle
    if value == StylePaneSortMethod.StyleType:
        return DocPr.StylePaneSortMethodType
    return DocPr.StylePaneSortMethodDefault


def table_style_override_type_to_xml(value: TableStyleOverrideType) -> str:
    if value == TableStyleOverrideType.OddRowBanding:
        return "band1Horz"
    if value == TableStyleOverrideType.OddColumnBanding:
        return "band1Vert"
    if value == TableStyleOverrideType.EvenRowBanding:
        return "band2Horz"
    if value == TableStyleOverrideType.EvenColumnBanding:
        return "band2Vert"
    if value == TableStyleOverrideType.FirstColumn:
        return "firstCol"
    if value == TableStyleOverrideType.FirstRow:
        return "firstRow"
    if value == TableStyleOverrideType.LastColumn:
        return "lastCol"
    if value == TableStyleOverrideType.LastRow:
        return "lastRow"
    if value == TableStyleOverrideType.TopRightCell:
        return "neCell"
    if value == TableStyleOverrideType.TopLeftCell:
        return "nwCell"
    if value == TableStyleOverrideType.BottomRightCell:
        return "seCell"
    if value == TableStyleOverrideType.BottomLeftCell:
        return "swCell"
    return "wholeTable"


def text_orientation_to_xml(value: TextOrientation, isDocx: bool, compliance: OoxmlComplianceCore) -> str:
    is_iso_strict = isDocx and (compliance == OoxmlComplianceCore.IsoStrict)

    if value == TextOrientation.Upward:
        if isDocx:
            return "lr" if is_iso_strict else "btLr"
        return "bt-lr"
    if value == TextOrientation.Horizontal:
        if isDocx:
            return "tb" if is_iso_strict else "lrTb"
        return "lr-tb"
    if value == TextOrientation.HorizontalRotatedFarEast:
        if isDocx:
            return "tbV" if is_iso_strict else "lrTbV"
        return "lr-tb-v"
    if value == TextOrientation.VerticalFarEast:
        if isDocx:
            return "rlV" if is_iso_strict else "tbRlV"
        return "tb-rl-v"
    if value == TextOrientation.Downward:
        if isDocx:
            return "rl" if is_iso_strict else "tbRl"
        return "tb-rl"
    if value == TextOrientation.VerticalRotatedFarEast:
        if isDocx:
            return "lrV" if is_iso_strict else "tbLrV"
        return "tb-lr-v"
    return ""


def texture_index_to_xml(value: TextureIndex, isDocx: bool) -> str:
    forms = {
        TextureIndex.TextureNone: ("clear", "clear"),
        TextureIndex.TextureNil: ("nil", "nil"),
        TextureIndex.TextureSolid: ("solid", "solid"),
        TextureIndex.TextureDarkHorizontal: ("horzStripe", "horz-stripe"),
        TextureIndex.TextureDarkVertical: ("vertStripe", "vert-stripe"),
        TextureIndex.TextureDarkDiagonalDown: ("reverseDiagStripe", "reverse-diag-stripe"),
        TextureIndex.TextureDarkDiagonalUp: ("diagStripe", "diag-stripe"),
        TextureIndex.TextureDarkCross: ("horzCross", "horz-cross"),
        TextureIndex.TextureDarkDiagonalCross: ("diagCross", "diag-cross"),
        TextureIndex.TextureHorizontal: ("thinHorzStripe", "thin-horz-stripe"),
        TextureIndex.TextureVertical: ("thinVertStripe", "thin-vert-stripe"),
        TextureIndex.TextureDiagonalDown: ("thinReverseDiagStripe", "thin-reverse-diag-stripe"),
        TextureIndex.TextureDiagonalUp: ("thinDiagStripe", "thin-diag-stripe"),
        TextureIndex.TextureCross: ("thinHorzCross", "thin-horz-cross"),
        TextureIndex.TextureDiagonalCross: ("thinDiagCross", "thin-diag-cross"),
        TextureIndex.Texture5Percent: ("pct5", "pct-5"),
        TextureIndex.Texture10Percent: ("pct10", "pct-10"),
        TextureIndex.Texture12Pt5Percent: ("pct12", "pct-12"),
        TextureIndex.Texture15Percent: ("pct15", "pct-15"),
        TextureIndex.Texture20Percent: ("pct20", "pct-20"),
        TextureIndex.Texture25Percent: ("pct25", "pct-25"),
        TextureIndex.Texture30Percent: ("pct30", "pct-30"),
        TextureIndex.Texture35Percent: ("pct35", "pct-35"),
        TextureIndex.Texture37Pt5Percent: ("pct37", "pct-37"),
        TextureIndex.Texture40Percent: ("pct40", "pct-40"),
        TextureIndex.Texture45Percent: ("pct45", "pct-45"),
        TextureIndex.Texture50Percent: ("pct50", "pct-50"),
        TextureIndex.Texture55Percent: ("pct55", "pct-55"),
        TextureIndex.Texture60Percent: ("pct60", "pct-60"),
        TextureIndex.Texture62Pt5Percent: ("pct62", "pct-62"),
        TextureIndex.Texture65Percent: ("pct65", "pct-65"),
        TextureIndex.Texture70Percent: ("pct70", "pct-70"),
        TextureIndex.Texture75Percent: ("pct75", "pct-75"),
        TextureIndex.Texture80Percent: ("pct80", "pct-80"),
        TextureIndex.Texture85Percent: ("pct85", "pct-85"),
        TextureIndex.Texture87Pt5Percent: ("pct87", "pct-87"),
        TextureIndex.Texture90Percent: ("pct90", "pct-90"),
        TextureIndex.Texture95Percent: ("pct95", "pct-95"),
        TextureIndex.Texture2Pt5Percent: ("pct5", "pct-5"),
        TextureIndex.Texture7Pt5Percent: ("pct10", "pct-10"),
        TextureIndex.Texture17Pt5Percent: ("pct20", "pct-20"),
        TextureIndex.Texture22Pt5Percent: ("pct25", "pct-25"),
        TextureIndex.Texture27Pt5Percent: ("pct30", "pct-30"),
        TextureIndex.Texture32Pt5Percent: ("pct35", "pct-35"),
        TextureIndex.Texture42Pt5Percent: ("pct40", "pct-40"),
        TextureIndex.Texture47Pt5Percent: ("pct45", "pct-45"),
        TextureIndex.Texture52Pt5Percent: ("pct50", "pct-50"),
        TextureIndex.Texture57Pt5Percent: ("pct55", "pct-55"),
        TextureIndex.Texture67Pt5Percent: ("pct65", "pct-65"),
        TextureIndex.Texture72Pt5Percent: ("pct70", "pct-70"),
        TextureIndex.Texture77Pt5Percent: ("pct80", "pct-80"),
        TextureIndex.Texture82Pt5Percent: ("pct85", "pct-85"),
        TextureIndex.Texture92Pt5Percent: ("pct90", "pct-90"),
        TextureIndex.Texture97Pt5Percent: ("pct95", "pct-95"),
    }
    form = forms.get(value)
    if form is None:
        return "nil"
    return form[0] if isDocx else form[1]


@overload
def xml_to_relative_vertical_position(value: str, /) -> RelativeVerticalPosition: ...
@overload
def xml_to_relative_vertical_position(value: str, defaultValue: RelativeVerticalPosition, /) -> RelativeVerticalPosition: ...
def xml_to_relative_vertical_position(value: str, defaultValue: RelativeVerticalPosition = ..., /) -> RelativeVerticalPosition:
    from aspose.words_foss.model.styles import styleconvertutil
    if defaultValue is ...:
        defaultValue = RelativeVerticalPosition.TableDefault
    return RelativeVerticalPosition(
        styleconvertutil.__relative_vertical_position_map.get_value(value, int(defaultValue))
    )


def xml_to_table_style_override_type(value: str) -> TableStyleOverrideType:
    kinds = {
        "band1Horz": TableStyleOverrideType.OddRowBanding,
        "band1Vert": TableStyleOverrideType.OddColumnBanding,
        "band2Horz": TableStyleOverrideType.EvenRowBanding,
        "band2Vert": TableStyleOverrideType.EvenColumnBanding,
        "firstCol": TableStyleOverrideType.FirstColumn,
        "firstRow": TableStyleOverrideType.FirstRow,
        "lastCol": TableStyleOverrideType.LastColumn,
        "lastRow": TableStyleOverrideType.LastRow,
        "neCell": TableStyleOverrideType.TopRightCell,
        "nwCell": TableStyleOverrideType.TopLeftCell,
        "seCell": TableStyleOverrideType.BottomRightCell,
        "swCell": TableStyleOverrideType.BottomLeftCell,
        "wholeTable": TableStyleOverrideType.WholeTable,
    }
    return kinds.get(value, TableStyleOverrideType.None_)


def xml_to_text_orientation(value: str, cInfo: OoxmlComplianceInfo) -> TextOrientation:
    if value == "lr":  # iso29500
        cInfo.mark_as_iso_transitional()
        return TextOrientation.Upward
    if value in ("btLr", "bt-lr"):
        return TextOrientation.Upward
    if value == "tb":  # iso29500
        cInfo.mark_as_iso_transitional()
        return TextOrientation.Horizontal
    if value in ("lrTb", "lr-tb"):
        return TextOrientation.Horizontal
    if value == "tbV":  # iso29500
        cInfo.mark_as_iso_transitional()
        return TextOrientation.HorizontalRotatedFarEast
    if value in ("lrTbV", "lr-tb-v"):
        return TextOrientation.HorizontalRotatedFarEast
    if value == "rlV":  # iso29500
        cInfo.mark_as_iso_transitional()
        return TextOrientation.VerticalFarEast
    if value in ("tbRlV", "tb-rl-v"):
        return TextOrientation.VerticalFarEast
    if value == "rl":  # iso29500
        cInfo.mark_as_iso_transitional()
        return TextOrientation.Downward
    if value in ("tbRl", "tb-rl"):
        return TextOrientation.Downward
    if value in ("tb-lr-v", "tbLrV"):
        return TextOrientation.VerticalRotatedFarEast
    if value == "lrV":  # iso29500
        cInfo.mark_as_iso_transitional()
        return TextOrientation.VerticalRotatedFarEast
    return TextOrientation.Horizontal


def xml_to_texture_index(value: str) -> TextureIndex:
    kinds = {
        "clear": TextureIndex.TextureNone,
        "nil": TextureIndex.TextureNil,
        "solid": TextureIndex.TextureSolid,
        "horzStripe": TextureIndex.TextureDarkHorizontal,
        "horz-stripe": TextureIndex.TextureDarkHorizontal,
        "vertStripe": TextureIndex.TextureDarkVertical,
        "vert-stripe": TextureIndex.TextureDarkVertical,
        "reverseDiagStripe": TextureIndex.TextureDarkDiagonalDown,
        "reverse-diag-stripe": TextureIndex.TextureDarkDiagonalDown,
        "diagStripe": TextureIndex.TextureDarkDiagonalUp,
        "diag-stripe": TextureIndex.TextureDarkDiagonalUp,
        "horzCross": TextureIndex.TextureDarkCross,
        "horz-cross": TextureIndex.TextureDarkCross,
        "diagCross": TextureIndex.TextureDarkDiagonalCross,
        "diag-cross": TextureIndex.TextureDarkDiagonalCross,
        "thinHorzStripe": TextureIndex.TextureHorizontal,
        "thin-horz-stripe": TextureIndex.TextureHorizontal,
        "thinVertStripe": TextureIndex.TextureVertical,
        "thin-vert-stripe": TextureIndex.TextureVertical,
        "thinReverseDiagStripe": TextureIndex.TextureDiagonalDown,
        "thin-reverse-diag-stripe": TextureIndex.TextureDiagonalDown,
        "thinDiagStripe": TextureIndex.TextureDiagonalUp,
        "thin-diag-stripe": TextureIndex.TextureDiagonalUp,
        "thinHorzCross": TextureIndex.TextureCross,
        "thin-horz-cross": TextureIndex.TextureCross,
        "thinDiagCross": TextureIndex.TextureDiagonalCross,
        "thin-diag-cross": TextureIndex.TextureDiagonalCross,
        "pct5": TextureIndex.Texture5Percent,
        "pct-5": TextureIndex.Texture5Percent,
        "pct10": TextureIndex.Texture10Percent,
        "pct-10": TextureIndex.Texture10Percent,
        "pct12": TextureIndex.Texture12Pt5Percent,
        "pct-12": TextureIndex.Texture12Pt5Percent,
        "pct15": TextureIndex.Texture15Percent,
        "pct-15": TextureIndex.Texture15Percent,
        "pct20": TextureIndex.Texture20Percent,
        "pct-20": TextureIndex.Texture20Percent,
        "pct25": TextureIndex.Texture25Percent,
        "pct-25": TextureIndex.Texture25Percent,
        "pct30": TextureIndex.Texture30Percent,
        "pct-30": TextureIndex.Texture30Percent,
        "pct35": TextureIndex.Texture35Percent,
        "pct-35": TextureIndex.Texture35Percent,
        "pct37": TextureIndex.Texture37Pt5Percent,
        "pct-37": TextureIndex.Texture37Pt5Percent,
        "pct40": TextureIndex.Texture40Percent,
        "pct-40": TextureIndex.Texture40Percent,
        "pct45": TextureIndex.Texture45Percent,
        "pct-45": TextureIndex.Texture45Percent,
        "pct50": TextureIndex.Texture50Percent,
        "pct-50": TextureIndex.Texture50Percent,
        "pct55": TextureIndex.Texture55Percent,
        "pct-55": TextureIndex.Texture55Percent,
        "pct60": TextureIndex.Texture60Percent,
        "pct-60": TextureIndex.Texture60Percent,
        "pct62": TextureIndex.Texture62Pt5Percent,
        "pct-62": TextureIndex.Texture62Pt5Percent,
        "pct65": TextureIndex.Texture65Percent,
        "pct-65": TextureIndex.Texture65Percent,
        "pct70": TextureIndex.Texture70Percent,
        "pct-70": TextureIndex.Texture70Percent,
        "pct75": TextureIndex.Texture75Percent,
        "pct-75": TextureIndex.Texture75Percent,
        "pct80": TextureIndex.Texture80Percent,
        "pct-80": TextureIndex.Texture80Percent,
        "pct85": TextureIndex.Texture85Percent,
        "pct-85": TextureIndex.Texture85Percent,
        "pct87": TextureIndex.Texture87Pt5Percent,
        "pct-87": TextureIndex.Texture87Pt5Percent,
        "pct90": TextureIndex.Texture90Percent,
        "pct-90": TextureIndex.Texture90Percent,
        "pct95": TextureIndex.Texture95Percent,
        "pct-95": TextureIndex.Texture95Percent,
    }
    return kinds.get(value, TextureIndex.TextureNone)