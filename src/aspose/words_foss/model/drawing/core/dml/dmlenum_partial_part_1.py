from __future__ import annotations
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype import DmlPathShadeType
    from aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode import DmlTileFlipMode
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
    from aspose.words_foss.model.formatting.schemecolor import SchemeColor
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.wrapside import WrapSide
else:
    ArrowLength = _lazy_import(globals(), 'ArrowLength', 'aspose.words_foss.model.drawing.arrowlength', 'ArrowLength')
    ArrowType = _lazy_import(globals(), 'ArrowType', 'aspose.words_foss.model.drawing.arrowtype', 'ArrowType')
    ArrowWidth = _lazy_import(globals(), 'ArrowWidth', 'aspose.words_foss.model.drawing.arrowwidth', 'ArrowWidth')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    DmlPathShadeType = _lazy_import(globals(), 'DmlPathShadeType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype', 'DmlPathShadeType')
    DmlTileFlipMode = _lazy_import(globals(), 'DmlTileFlipMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode', 'DmlTileFlipMode')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')
    SchemeColor = _lazy_import(globals(), 'SchemeColor', 'aspose.words_foss.model.formatting.schemecolor', 'SchemeColor')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')


def arrow_length_to_dml(value: ArrowLength) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__arrow_length_map.get_value(int(value), "")


def arrow_type_to_dml(value: ArrowType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__arrow_type_map.get_value(int(value), "")


def arrow_width_to_dml(value: ArrowWidth) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__arrow_width_map.get_value(int(value), "")


def bw_mode_to_dml(value: BWMode) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__bw_mode_map.get_value(int(value), "")


def compound_line_type_to_dml(value: ShapeLineStyle) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__compound_line_type_map.get_value(int(value), "")


def dash_style_to_dml(value: DashStyle) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__dash_style_map.get_value(int(value), "")


def dml_to_arrow_length(value: str) -> ArrowLength:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    # In Dml by default Medium.
    return ArrowLength(dmlenum.__arrow_length_map.get_value(value, int(ArrowLength.Medium)))


def dml_to_arrow_type(value: str) -> ArrowType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return ArrowType(dmlenum.__arrow_type_map.get_value(value, int(ArrowType.Default)))


def dml_to_arrow_width(value: str) -> ArrowWidth:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    # In Dml by default Medium.
    return ArrowWidth(dmlenum.__arrow_width_map.get_value(value, int(ArrowWidth.Medium)))


def dml_to_bw_mode(value: str) -> BWMode:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return BWMode(dmlenum.__bw_mode_map.get_value(value, int(BWMode.Default)))


def dml_to_compound_line_type(value: str) -> ShapeLineStyle:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return ShapeLineStyle(dmlenum.__compound_line_type_map.get_value(value, int(ShapeLineStyle.Single)))


def dml_to_dash_style(value: str) -> DashStyle:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DashStyle(dmlenum.__dash_style_map.get_value(value, int(DashStyle.Default)))


def dml_to_end_cap(value: str) -> EndCap:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return EndCap(dmlenum.__end_cap_map.get_value(value, int(EndCap.Flat)))


def dml_to_horizontal_alignment(value: str) -> HorizontalAlignment:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return HorizontalAlignment(
        dmlenum.__horizontal_alignment_map.get_value(value, int(HorizontalAlignment.Default))
    )


def dml_to_inset_pen(value: str) -> bool:
    return "in" == value


def dml_to_line_ending_cap_type(value: str) -> EndCap:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return EndCap(dmlenum.__line_ending_cap_type_map.get_value(value, int(EndCap.Flat)))


def dml_to_path_shade_type(value: str) -> DmlPathShadeType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlPathShadeType(dmlenum.__path_shade_type.get_value(value, int(DmlPathShadeType.Shape)))


def dml_to_preset_dash_type(value: str) -> DashStyle:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DashStyle(dmlenum.__preset_dash_type_map.get_value(value))


def dml_to_relative_height(value: str) -> RelativeVerticalSize:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return RelativeVerticalSize(
        dmlenum.__relative_vertical_size_map.get_value(value, int(RelativeVerticalSize.Default))
    )


def dml_to_relative_horizontal_position(value: str) -> RelativeHorizontalPosition:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return RelativeHorizontalPosition(
        dmlenum.__relative_horizontal_position_map.get_value(value, int(RelativeHorizontalPosition.Default))
    )


def dml_to_relative_vertical_position(value: str) -> RelativeVerticalPosition:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return RelativeVerticalPosition(
        dmlenum.__relative_vertical_position_map.get_value(value, int(RelativeVerticalPosition.TextFrameDefault))
    )


def dml_to_relative_width(value: str) -> RelativeHorizontalSize:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return RelativeHorizontalSize(
        dmlenum.__relative_horizontal_size_map.get_value(value, int(RelativeHorizontalSize.Default))
    )


def dml_to_scheme_color(value: str) -> SchemeColor:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return SchemeColor(dmlenum.__scheme_color_map.get_value(value, int(SchemeColor.Default)))


def dml_to_shape_line_style(value: str) -> ShapeLineStyle:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return ShapeLineStyle(dmlenum.__shape_line_style_map.get_value(value, int(ShapeLineStyle.Default)))


def dml_to_tile_flip_mode(value: str) -> DmlTileFlipMode:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlTileFlipMode(dmlenum.__tile_flip_mode_map.get_value(value, int(DmlTileFlipMode.None_)))


def dml_to_vertical_alignment(value: str) -> VerticalAlignment:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return VerticalAlignment(dmlenum.__vertical_alignment_map.get_value(value, int(VerticalAlignment.Default)))


def dml_to_wrap_side(value: str) -> WrapSide:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return WrapSide(dmlenum.__wrap_side_map.get_value(value, int(WrapSide.Default)))


def end_cap_to_dml(value: EndCap) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__end_cap_map.get_value(int(value), "")


def horizontal_alignment_to_dml(value: object) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    enum_value = HorizontalAlignment(value) if value is not None else HorizontalAlignment.Default
    return dmlenum.__horizontal_alignment_map.get_value(int(enum_value))


def inset_pen_to_dml(value: bool) -> str:
    return "in" if value else "ctr"


def line_ending_cap_type_to_dml(value: EndCap) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__line_ending_cap_type_map.get_value(int(value), "")


def path_shade_type_to_dml(value: DmlPathShadeType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__path_shade_type.get_value(int(value), "")


def preset_dash_type_to_dml(value: DashStyle) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__preset_dash_type_map.get_value(int(value), "")


def relative_height_to_dml(value: object) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    enum_value = RelativeVerticalSize(value) if value is not None else RelativeVerticalSize.Default
    return dmlenum.__relative_vertical_size_map.get_value(int(enum_value))


def relative_horizontal_position_to_dml(value: object) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    enum_value = (
        RelativeHorizontalPosition(value)
        if value is not None
        else RelativeHorizontalPosition.Default
    )
    return dmlenum.__relative_horizontal_position_map.get_value(int(enum_value))


def relative_vertical_position_to_dml(value: object) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    enum_value = (
        RelativeVerticalPosition(value)
        if value is not None
        else RelativeVerticalPosition.TextFrameDefault
    )
    return dmlenum.__relative_vertical_position_map.get_value(int(enum_value))


def relative_width_to_dml(value: object) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    enum_value = RelativeHorizontalSize(value) if value is not None else RelativeHorizontalSize.Default
    return dmlenum.__relative_horizontal_size_map.get_value(int(enum_value))


def scheme_color_to_dml(value: SchemeColor) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__scheme_color_map.get_value(int(value), "")


def shape_line_style_to_dml(value: ShapeLineStyle) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__shape_line_style_map.get_value(int(value), "")


def tile_flip_mode_to_dml(value: DmlTileFlipMode) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__tile_flip_mode_map.get_value(int(value), "")


def vertical_alignment_to_dml(value: object) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    enum_value = VerticalAlignment(value) if value is not None else VerticalAlignment.Default
    return dmlenum.__vertical_alignment_map.get_value(int(enum_value))


def wrap_side_to_dml(value: WrapSide) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__wrap_side_map.get_value(int(value), "")