from __future__ import annotations
from aspose.words_foss.model.framesets.framesetbordertype import FramesetBorderType
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.tables.preferredwidthtype import PreferredWidthType
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fonts.fontpitch import FontPitch
    from aspose.words_foss.model.framesets.framelayouttype import FrameLayoutType
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
    from aspose.words_foss.model.settings.screensize import ScreenSize
else:
    FontPitch = _lazy_import(globals(), 'FontPitch', 'aspose.words_foss.model.fonts.fontpitch', 'FontPitch')
    FrameLayoutType = _lazy_import(globals(), 'FrameLayoutType', 'aspose.words_foss.model.framesets.framelayouttype', 'FrameLayoutType')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')
    ScreenSize = _lazy_import(globals(), 'ScreenSize', 'aspose.words_foss.model.settings.screensize', 'ScreenSize')


def font_pitch_to_xml(value: FontPitch) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__font_pitch_map.get_value(int(value), "")


def frame_layout_type_to_nrx(value: FrameLayoutType) -> str:
    if value == FrameLayoutType.Horizontal:
        return "cols"
    if value == FrameLayoutType.Vertical:
        return "rows"
    return ""


def frameset_border_type_to_nrx(value: FramesetBorderType) -> str:
    if value == FramesetBorderType.Simple:
        return "flatBorders"
    if value == FramesetBorderType.None_:
        return "noBorder"
    return ""


def horizontal_alignment_to_xml(value: HorizontalAlignment) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__horizontal_alignment_map.get_value(int(value), "")


def length_type_to_xml(value: PreferredWidthType) -> str:
    if value == PreferredWidthType.Percent:
        return "pct"
    if value == PreferredWidthType.Points:
        return "dxa"
    if value == PreferredWidthType.Auto:
        return "auto"
    return ""


def nrx_to_frame_layout_type(value: str) -> FrameLayoutType:
    if value == "cols":
        return FrameLayoutType.Horizontal
    if value == "rows":
        return FrameLayoutType.Vertical
    return FrameLayoutType.None_


def nrx_to_frameset_border_type(value: str) -> FramesetBorderType:
    if value == "flatBorders":
        return FramesetBorderType.Simple
    if value == "noBorder":
        return FramesetBorderType.None_
    return FramesetBorderType.Raised


def relative_height_to_xml(value: RelativeVerticalSize) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__relative_vertical_size_map.get_value(int(value), "")


def relative_horizontal_position_to_xml(value: RelativeHorizontalPosition) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__relative_horizontal_position_map.get_value(int(value), "")


def relative_width_to_xml(value: RelativeHorizontalSize) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__relative_horizontal_size_map.get_value(int(value), "")


def screen_size_to_xml(value: ScreenSize) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__screen_size_map.get_value(int(value), "")


def style_identifier_to_xml(styleIdentifier: StyleIdentifier, defaultValue: str) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__style_identifier_map.get_value(int(styleIdentifier), defaultValue)


def style_name_to_xml(value: str) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__style_name_map.get_key(value, value)


def vertical_alignment_to_xml(value: VerticalAlignment) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__vertical_alignment_map.get_value(int(value), "")


def xml_to_font_pitch(value: str) -> FontPitch:
    from aspose.words_foss.model.styles import styleconvertutil
    return FontPitch(styleconvertutil.__font_pitch_map.get_value(value, int(FontPitch.Default)))


def xml_to_horizontal_alignment(value: str) -> HorizontalAlignment:
    from aspose.words_foss.model.styles import styleconvertutil
    return HorizontalAlignment(
        styleconvertutil.__horizontal_alignment_map.get_value(value, int(HorizontalAlignment.None_))
    )


def xml_to_length_type(value: str) -> PreferredWidthType:
    # WORDSNET-26396 Ignore case for preferred width type value.
    lowered = value.lower()
    if lowered == "pct":
        return PreferredWidthType.Percent
    if lowered == "dxa":
        return PreferredWidthType.Points
    if lowered == "auto":
        return PreferredWidthType.Auto
    if lowered == "nil":
        return PreferredWidthType(0)
    return PreferredWidthType.Auto


def xml_to_relative_height(value: str) -> RelativeVerticalSize:
    from aspose.words_foss.model.styles import styleconvertutil
    return RelativeVerticalSize(
        styleconvertutil.__relative_vertical_size_map.get_value(value, int(RelativeVerticalSize.Default))
    )


def xml_to_relative_horizontal_position(value: str) -> RelativeHorizontalPosition:
    from aspose.words_foss.model.styles import styleconvertutil
    return RelativeHorizontalPosition(
        styleconvertutil.__relative_horizontal_position_map.get_value(
            value, int(RelativeHorizontalPosition.Default)
        )
    )


def xml_to_relative_width(value: str) -> RelativeHorizontalSize:
    from aspose.words_foss.model.styles import styleconvertutil
    return RelativeHorizontalSize(
        styleconvertutil.__relative_horizontal_size_map.get_value(value, int(RelativeHorizontalSize.Default))
    )


def xml_to_screen_size(value: str) -> ScreenSize:
    from aspose.words_foss.model.styles import styleconvertutil
    return ScreenSize(styleconvertutil.__screen_size_map.get_value(value, int(ScreenSize.Size800x600)))


def xml_to_style_identifier(value: str) -> StyleIdentifier:
    from aspose.words_foss.model.styles import styleconvertutil
    return StyleIdentifier(styleconvertutil.__style_identifier_map.get_value(value, int(StyleIdentifier.User)))


def xml_to_style_name(value: str) -> str:
    from aspose.words_foss.model.styles import styleconvertutil
    return styleconvertutil.__style_name_map.get_value(value, value)


def xml_to_table_relative_horizontal_position(value: str) -> RelativeHorizontalPosition:
    # Mimics MS Word behavior which
    # sets relative horizontal position to "page" if "column" position is specified in XML.
    # 'column' cannot be added to the map as the same map is used for reading VML shape position
    # and there is no such substitution for VML.
    if value == "column":
        return RelativeHorizontalPosition.Page
    return xml_to_relative_horizontal_position(value)


def xml_to_vertical_alignment(value: str) -> VerticalAlignment:
    from aspose.words_foss.model.styles import styleconvertutil
    return VerticalAlignment(
        styleconvertutil.__vertical_alignment_map.get_value(value, int(VerticalAlignment.None_))
    )