from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import arrow_length_to_dml, arrow_type_to_dml, arrow_width_to_dml, bw_mode_to_dml, compound_line_type_to_dml, dml_to_arrow_length, dml_to_arrow_type, dml_to_arrow_width, dml_to_bw_mode, dml_to_compound_line_type, dml_to_horizontal_alignment, dml_to_line_ending_cap_type, dml_to_path_shade_type, dml_to_preset_dash_type, dml_to_relative_height, dml_to_relative_horizontal_position, dml_to_relative_vertical_position, dml_to_relative_width, dml_to_tile_flip_mode, dml_to_vertical_alignment, dml_to_wrap_side, horizontal_alignment_to_dml, line_ending_cap_type_to_dml, path_shade_type_to_dml, preset_dash_type_to_dml, relative_height_to_dml, relative_horizontal_position_to_dml, relative_vertical_position_to_dml, relative_width_to_dml, tile_flip_mode_to_dml, vertical_alignment_to_dml, wrap_side_to_dml
from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_2 import capitalization_to_dml, compression_state_to_dml, dml_to_capitalization, dml_to_compression_state, dml_to_effect_blend_mode, dml_to_font_alignment, dml_to_font_collection_index, dml_to_path_fill_mode, dml_to_pattern_type, dml_to_preset_camera_type, dml_to_preset_shadow, dml_to_rectangle_alignment, dml_to_shape_text_orientation, dml_to_text_alignment, dml_to_text_anchoring_type, dml_to_text_horizontal_overflow_type, dml_to_text_strike, dml_to_text_underline_type, dml_to_text_vertical_overflow_type, dml_to_text_wrapping_type, effect_blend_mode_to_dml, fix_unsupported_value, font_alignment_to_dml, font_collection_index_to_dml, is_not_supported_value, path_fill_mode_to_dml, pattern_type_to_dml, preset_camera_type_to_dml, preset_shadow_to_dml, rectangle_alignment_to_dml, shape_text_orientation_to_dml, text_alignment_to_dml, text_anchoring_type_to_dml, text_horizontal_overflow_type_to_dml, text_strike_to_dml, text_underline_type_to_dml, text_vertical_overflow_type_to_dml, text_wrapping_type_to_dml
from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_3 import bevel_preset_type_to_dml, dml_preset_geom_to_shape_type, dml_to_bevel_preset_type, dml_to_effect_dag_type, dml_to_light_rig_direction, dml_to_light_rig_type, dml_to_preset_material, dml_to_text_bullet_type, dml_to_text_shape_type, effect_dag_type_to_dml, has_vml_preset_geometry, light_rig_direction_to_dml, light_rig_type_dml, preset_material_to_dml, tab_alignment_to_dml, text_bullet_type_to_dml, text_shape_type_to_dml
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.text.underline import Underline
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import dash_style_to_dml
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import dml_to_dash_style
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import dml_to_end_cap
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import dml_to_inset_pen
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import dml_to_scheme_color
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import dml_to_shape_line_style
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import end_cap_to_dml
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import inset_pen_to_dml
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import scheme_color_to_dml
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_1 import shape_line_style_to_dml
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_3 import dml_to_tab_alignment
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_3 import is_custom_geometry_shape_fallback
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_3 import shape_type_to_dml_preset_geom
    from aspose.words_foss.model.drawing.core.dml.dmlenum_partial_part_3 import shape_type_to_dml_preset_text_wrap_type
    from aspose.words_foss.model.drawing.arrowlength import ArrowLength
    from aspose.words_foss.model.drawing.arrowtype import ArrowType
    from aspose.words_foss.model.drawing.arrowwidth import ArrowWidth
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.dashstyle import DashStyle
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevelpresettype import DmlBevelPresetType
    from aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization import DmlCapitalization
    from aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate import DmlCompressionState
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode import DmlEffectBlendMode
    from aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment import DmlFontAlignment
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex import DmlFontCollectionIndex
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigdirection import DmlLightRigDirection
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigtype import DmlLightRigType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode import DmlPathFillMode
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype import DmlPathShadeType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetcameratype import DmlPresetCameraType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetmaterialtype import DmlPresetMaterialType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlpresetshadow import DmlPresetShadow
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype import DmlTextAnchoringType
    from aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype import DmlTextBulletType
    from aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype import DmlTextHorizontalOverflowType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype import DmlTextShapeType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextstrike import DmlTextStrike
    from aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype import DmlTextVerticalOverflowType
    from aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode import DmlTileFlipMode
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.effectdagtype import EffectDagType
    from aspose.words_foss.model.drawing.endcap import EndCap
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.relativehorizontalsize import RelativeHorizontalSize
    from aspose.words_foss.model.drawing.relativeverticalsize import RelativeVerticalSize
    from aspose.words_foss.model.formatting.schemecolor import SchemeColor
    from aspose.words_foss.model.drawing.shapelinestyle import ShapeLineStyle
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.wrapside import WrapSide
else:
    ArrowLength = _lazy_import(globals(), 'ArrowLength', 'aspose.words_foss.model.drawing.arrowlength', 'ArrowLength')
    ArrowType = _lazy_import(globals(), 'ArrowType', 'aspose.words_foss.model.drawing.arrowtype', 'ArrowType')
    ArrowWidth = _lazy_import(globals(), 'ArrowWidth', 'aspose.words_foss.model.drawing.arrowwidth', 'ArrowWidth')
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DashStyle = _lazy_import(globals(), 'DashStyle', 'aspose.words_foss.model.drawing.dashstyle', 'DashStyle')
    DmlBevelPresetType = _lazy_import(globals(), 'DmlBevelPresetType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevelpresettype', 'DmlBevelPresetType')
    DmlCapitalization = _lazy_import(globals(), 'DmlCapitalization', 'aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization', 'DmlCapitalization')
    DmlCompressionState = _lazy_import(globals(), 'DmlCompressionState', 'aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate', 'DmlCompressionState')
    DmlEffectBlendMode = _lazy_import(globals(), 'DmlEffectBlendMode', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode', 'DmlEffectBlendMode')
    DmlFontAlignment = _lazy_import(globals(), 'DmlFontAlignment', 'aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment', 'DmlFontAlignment')
    DmlFontCollectionIndex = _lazy_import(globals(), 'DmlFontCollectionIndex', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex', 'DmlFontCollectionIndex')
    DmlLightRigDirection = _lazy_import(globals(), 'DmlLightRigDirection', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigdirection', 'DmlLightRigDirection')
    DmlLightRigType = _lazy_import(globals(), 'DmlLightRigType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrigtype', 'DmlLightRigType')
    DmlPathFillMode = _lazy_import(globals(), 'DmlPathFillMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode', 'DmlPathFillMode')
    DmlPathShadeType = _lazy_import(globals(), 'DmlPathShadeType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathshadetype', 'DmlPathShadeType')
    DmlPresetCameraType = _lazy_import(globals(), 'DmlPresetCameraType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetcameratype', 'DmlPresetCameraType')
    DmlPresetMaterialType = _lazy_import(globals(), 'DmlPresetMaterialType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetmaterialtype', 'DmlPresetMaterialType')
    DmlPresetShadow = _lazy_import(globals(), 'DmlPresetShadow', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlpresetshadow', 'DmlPresetShadow')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    DmlTextAnchoringType = _lazy_import(globals(), 'DmlTextAnchoringType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype', 'DmlTextAnchoringType')
    DmlTextBulletType = _lazy_import(globals(), 'DmlTextBulletType', 'aspose.words_foss.model.drawing.core.dml.text.bullets.dmltextbullettype', 'DmlTextBulletType')
    DmlTextHorizontalOverflowType = _lazy_import(globals(), 'DmlTextHorizontalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype', 'DmlTextHorizontalOverflowType')
    DmlTextShapeType = _lazy_import(globals(), 'DmlTextShapeType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextshapetype', 'DmlTextShapeType')
    DmlTextStrike = _lazy_import(globals(), 'DmlTextStrike', 'aspose.words_foss.model.drawing.core.dml.text.dmltextstrike', 'DmlTextStrike')
    DmlTextVerticalOverflowType = _lazy_import(globals(), 'DmlTextVerticalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype', 'DmlTextVerticalOverflowType')
    DmlTileFlipMode = _lazy_import(globals(), 'DmlTileFlipMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmltileflipmode', 'DmlTileFlipMode')
    EffectDagType = _lazy_import(globals(), 'EffectDagType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.effectdagtype', 'EffectDagType')
    EndCap = _lazy_import(globals(), 'EndCap', 'aspose.words_foss.model.drawing.endcap', 'EndCap')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')
    RelativeHorizontalSize = _lazy_import(globals(), 'RelativeHorizontalSize', 'aspose.words_foss.model.drawing.relativehorizontalsize', 'RelativeHorizontalSize')
    RelativeVerticalSize = _lazy_import(globals(), 'RelativeVerticalSize', 'aspose.words_foss.model.drawing.relativeverticalsize', 'RelativeVerticalSize')
    SchemeColor = _lazy_import(globals(), 'SchemeColor', 'aspose.words_foss.model.formatting.schemecolor', 'SchemeColor')
    ShapeLineStyle = _lazy_import(globals(), 'ShapeLineStyle', 'aspose.words_foss.model.drawing.shapelinestyle', 'ShapeLineStyle')
    ShapeTextOrientation = _lazy_import(globals(), 'ShapeTextOrientation', 'aspose.words_foss.model.drawing.shapetextorientation', 'ShapeTextOrientation')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')

__shape_type_to_preset_text_wrap_type_map: IntToIntDictionary = IntToIntDictionary()
__shape_type_to_preset_map: IntToObjDictionary[str] = IntToObjDictionary()
__preset_to_shape_type_map: StringToIntDictionary = StringToIntDictionary()
__bw_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__shape_line_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__end_cap_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_horizontal_size_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_vertical_size_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_horizontal_position_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__relative_vertical_position_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__horizontal_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__vertical_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__wrap_side_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__scheme_color_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__dash_style_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__arrow_width_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__arrow_length_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__arrow_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__tile_flip_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__path_shade_type: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__line_ending_cap_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__compound_line_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__preset_dash_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_orientation_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_vertical_overflow_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_horizontal_overflow_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_anchoring_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_wrapping_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__font_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__capitalization_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_strike_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_underline_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__pattern_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__rectangle_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__compression_state_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__effect_blend_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__path_fill_mode_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__preset_shadow_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__font_collection_index_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_shape_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__camera_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__light_rig_direction_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__light_rig_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__preset_material_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__bevel_preset_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__text_bullet_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__tab_alignment_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__effect_dag_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    for run_key, run_value in (
        ("auto", int(BWMode.Automatic)),
        ("black", int(BWMode.Black)),
        ("blackGray", int(BWMode.BlackTextLine)),
        ("blackWhite", int(BWMode.HighContrast)),
        ("clr", int(BWMode.Color)),
        ("gray", int(BWMode.GrayScale)),
        ("grayWhite", int(BWMode.GrayOutline)),
        ("hidden", int(BWMode.DontShow)),
        ("invGray", int(BWMode.InverseGray)),
        ("ltGray", int(BWMode.LightGrayScale)),
        ("white", int(BWMode.White)),
    ):
        __bw_mode_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("sng", int(ShapeLineStyle.Single)),
        ("dbl", int(ShapeLineStyle.Double)),
        ("thinThick", int(ShapeLineStyle.ThinThick)),
        ("thickThin", int(ShapeLineStyle.ThickThin)),
        ("tri", int(ShapeLineStyle.Triple)),
    ):
        __shape_line_style_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("flat", int(EndCap.Flat)),
        ("sq", int(EndCap.Square)),
        ("rnd", int(EndCap.Round)),
    ):
        __end_cap_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("insideMargin", int(RelativeHorizontalSize.InnerMargin)),
        ("leftMargin", int(RelativeHorizontalSize.LeftMargin)),
        ("margin", int(RelativeHorizontalSize.Margin)),
        ("outsideMargin", int(RelativeHorizontalSize.OuterMargin)),
        ("page", int(RelativeHorizontalSize.Page)),
        ("rightMargin", int(RelativeHorizontalSize.RightMargin)),
    ):
        __relative_horizontal_size_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("bottomMargin", int(RelativeVerticalSize.BottomMargin)),
        ("insideMargin", int(RelativeVerticalSize.InnerMargin)),
        ("margin", int(RelativeVerticalSize.Margin)),
        ("outsideMargin", int(RelativeVerticalSize.OuterMargin)),
        ("page", int(RelativeVerticalSize.Page)),
        ("topMargin", int(RelativeVerticalSize.TopMargin)),
    ):
        __relative_vertical_size_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("character", int(RelativeHorizontalPosition.Character)),
        ("column", int(RelativeHorizontalPosition.Column)),
        ("insideMargin", int(RelativeHorizontalPosition.InsideMargin)),
        ("leftMargin", int(RelativeHorizontalPosition.LeftMargin)),
        ("margin", int(RelativeHorizontalPosition.Margin)),
        ("outsideMargin", int(RelativeHorizontalPosition.OutsideMargin)),
        ("page", int(RelativeHorizontalPosition.Page)),
        ("rightMargin", int(RelativeHorizontalPosition.RightMargin)),
    ):
        __relative_horizontal_position_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("bottomMargin", int(RelativeVerticalPosition.BottomMargin)),
        ("insideMargin", int(RelativeVerticalPosition.InsideMargin)),
        ("line", int(RelativeVerticalPosition.Line)),
        ("margin", int(RelativeVerticalPosition.Margin)),
        ("outsideMargin", int(RelativeVerticalPosition.OutsideMargin)),
        ("page", int(RelativeVerticalPosition.Page)),
        ("paragraph", int(RelativeVerticalPosition.Paragraph)),
        ("topMargin", int(RelativeVerticalPosition.TopMargin)),
    ):
        __relative_vertical_position_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("center", int(HorizontalAlignment.Center)),
        ("inside", int(HorizontalAlignment.Inside)),
        ("left", int(HorizontalAlignment.Left)),
        ("outside", int(HorizontalAlignment.Outside)),
        ("right", int(HorizontalAlignment.Right)),
    ):
        __horizontal_alignment_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("bottom", int(VerticalAlignment.Bottom)),
        ("center", int(VerticalAlignment.Center)),
        ("inside", int(VerticalAlignment.Inside)),
        ("outside", int(VerticalAlignment.Outside)),
        ("top", int(VerticalAlignment.Top)),
    ):
        __vertical_alignment_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("bothSides", int(WrapSide.Both)),
        ("largest", int(WrapSide.Largest)),
        ("left", int(WrapSide.Left)),
        ("right", int(WrapSide.Right)),
    ):
        __wrap_side_map.add_entry(run_key, run_value)

    run_data0 = [
        "accent1", "accent2", "accent3", "accent4", "accent5", "accent6", "bg1", "bg2", "dk1", "dk2",
        "folHlink", "hlink", "lt1", "lt2", "phClr", "tx1", "tx2",
    ]
    run_data1 = [
        int(SchemeColor.Accent1), int(SchemeColor.Accent2), int(SchemeColor.Accent3),
        int(SchemeColor.Accent4), int(SchemeColor.Accent5), int(SchemeColor.Accent6),
        int(SchemeColor.Background1), int(SchemeColor.Background2), int(SchemeColor.Dark1),
        int(SchemeColor.Dark2), int(SchemeColor.FollowedHyperlink), int(SchemeColor.Hyperlink),
        int(SchemeColor.Light1), int(SchemeColor.Light2), int(SchemeColor.Style), int(SchemeColor.Text1),
        int(SchemeColor.Text2),
    ]
    for run_index in range(len(run_data0)):
        __scheme_color_map.add_entry(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("dash", int(DashStyle.Dash)),
        ("dashDot", int(DashStyle.DashDot)),
        ("dot", int(DashStyle.Dot)),
        ("lgDash", int(DashStyle.LongDash)),
        ("lgDashDot", int(DashStyle.LongDashDot)),
        ("lgDashDotDot", int(DashStyle.LongDashDotDot)),
        ("solid", int(DashStyle.Solid)),
        ("sysDash", int(DashStyle.ShortDash)),
        ("sysDashDot", int(DashStyle.ShortDashDot)),
        ("sysDashDotDot", int(DashStyle.ShortDashDotDot)),
        ("sysDot", int(DashStyle.ShortDot)),
    ):
        __dash_style_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("arrow", int(ArrowType.Open)),
        ("diamond", int(ArrowType.Diamond)),
        ("none", int(ArrowType.None_)),
        ("oval", int(ArrowType.Oval)),
        ("stealth", int(ArrowType.Stealth)),
        ("triangle", int(ArrowType.Arrow)),
    ):
        __arrow_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("lg", int(ArrowLength.Long)),
        ("med", int(ArrowLength.Medium)),
        ("sm", int(ArrowLength.Short)),
    ):
        __arrow_length_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("lg", int(ArrowWidth.Wide)),
        ("med", int(ArrowWidth.Medium)),
        ("sm", int(ArrowWidth.Narrow)),
    ):
        __arrow_width_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("none", int(DmlTileFlipMode.None_)),
        ("x", int(DmlTileFlipMode.Horizontal)),
        ("y", int(DmlTileFlipMode.Vertical)),
        ("xy", int(DmlTileFlipMode.HorizontalAndVertical)),
    ):
        __tile_flip_mode_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("circle", int(DmlPathShadeType.Circle)),
        ("rect", int(DmlPathShadeType.Rectangle)),
        ("shape", int(DmlPathShadeType.Shape)),
    ):
        __path_shade_type.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("flat", int(EndCap.Flat)),
        ("rnd", int(EndCap.Round)),
        ("sq", int(EndCap.Square)),
    ):
        __line_ending_cap_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("sng", int(ShapeLineStyle.Single)),
        ("dbl", int(ShapeLineStyle.Double)),
        ("thickThin", int(ShapeLineStyle.ThickThin)),
        ("thinThick", int(ShapeLineStyle.ThinThick)),
        ("tri", int(ShapeLineStyle.Triple)),
    ):
        __compound_line_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("solid", int(DashStyle.Solid)),
        ("dot", int(DashStyle.Dot)),
        ("dash", int(DashStyle.Dash)),
        ("lgDash", int(DashStyle.LongDash)),
        ("dashDot", int(DashStyle.DashDot)),
        ("lgDashDot", int(DashStyle.LongDashDot)),
        ("lgDashDotDot", int(DashStyle.LongDashDotDot)),
        ("sysDash", int(DashStyle.ShortDash)),
        ("sysDot", int(DashStyle.ShortDot)),
        ("sysDashDot", int(DashStyle.ShortDashDot)),
        ("sysDashDotDot", int(DashStyle.ShortDashDotDot)),
    ):
        __preset_dash_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("eaVert", int(ShapeTextOrientation.VerticalFarEast)),
        ("horz", int(ShapeTextOrientation.Horizontal)),
        ("mongolianVert", int(ShapeTextOrientation.VerticalRotatedFarEast)),
        ("vert", int(ShapeTextOrientation.Downward)),
        ("vert270", int(ShapeTextOrientation.Upward)),
        ("wordArtVert", int(ShapeTextOrientation.WordArtVertical)),
        ("wordArtVertRtl", int(ShapeTextOrientation.WordArtVerticalRightToLeft)),
    ):
        __text_orientation_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("overflow", int(DmlTextHorizontalOverflowType.Overflow)),
        ("clip", int(DmlTextHorizontalOverflowType.Clip)),
    ):
        __text_horizontal_overflow_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("overflow", int(DmlTextVerticalOverflowType.Overflow)),
        ("ellipsis", int(DmlTextVerticalOverflowType.Ellipsis)),
        ("clip", int(DmlTextVerticalOverflowType.Clip)),
    ):
        __text_vertical_overflow_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("b", int(DmlTextAnchoringType.Bottom)),
        ("ctr", int(DmlTextAnchoringType.Center)),
        ("dist", int(DmlTextAnchoringType.Distributed)),
        ("just", int(DmlTextAnchoringType.Justified)),
        ("t", int(DmlTextAnchoringType.Top)),
    ):
        __text_anchoring_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("none", int(TextBoxWrapMode.None_)),
        ("square", int(TextBoxWrapMode.Square)),
    ):
        __text_wrapping_type_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("ctr", int(ParagraphAlignment.Center)),
        ("dist", int(ParagraphAlignment.Distributed)),
        ("just", int(ParagraphAlignment.Justify)),
        ("justLow", int(ParagraphAlignment.ArabicLowKashida)),
        ("l", int(ParagraphAlignment.Left)),
        ("r", int(ParagraphAlignment.Right)),
        ("thaiDist", int(ParagraphAlignment.ThaiDistributed)),
    ):
        __text_alignment_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("auto", int(DmlFontAlignment.Automatic)),
        ("base", int(DmlFontAlignment.Baseline)),
        ("b", int(DmlFontAlignment.Bottom)),
        ("ctr", int(DmlFontAlignment.Center)),
        ("t", int(DmlFontAlignment.Top)),
    ):
        __font_alignment_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("all", int(DmlCapitalization.All)),
        ("none", int(DmlCapitalization.None_)),
        ("small", int(DmlCapitalization.Small)),
    ):
        __capitalization_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("dblStrike", int(DmlTextStrike.Double)),
        ("noStrike", int(DmlTextStrike.No)),
        ("sngStrike", int(DmlTextStrike.Single)),
    ):
        __text_strike_map.add_entry(run_key, run_value)

    run_data0 = [
        "none", "words", "sng", "dbl", "heavy", "dotted", "dottedHeavy", "dash", "dashHeavy", "dashLong",
        "dashLongHeavy", "dotDash", "dotDashHeavy", "dotDotDash", "dotDotDashHeavy", "wavy", "wavyHeavy",
        "wavyDbl",
    ]
    run_data1 = [
        int(Underline.None_), int(Underline.Words), int(Underline.Single), int(Underline.Double),
        int(Underline.Thick), int(Underline.Dotted), int(Underline.DottedHeavy), int(Underline.Dash),
        int(Underline.DashHeavy), int(Underline.DashLong), int(Underline.DashLongHeavy),
        int(Underline.DotDash), int(Underline.DotDashHeavy), int(Underline.DotDotDash),
        int(Underline.DotDotDashHeavy), int(Underline.Wavy), int(Underline.WavyHeavy),
        int(Underline.WavyDouble),
    ]
    for run_index in range(len(run_data0)):
        __text_underline_type_map.add_entry(run_data0[run_index], run_data1[run_index])

    run_data0 = [
        "pct5", "pct10", "pct20", "pct25", "pct30", "pct40", "pct50", "pct60", "pct70", "pct75", "pct80",
        "pct90", "horz", "vert", "ltHorz", "ltVert", "dkHorz", "dkVert", "narHorz", "narVert", "dashHorz",
        "dashVert", "cross", "dnDiag", "upDiag", "ltDnDiag", "ltUpDiag", "dkDnDiag", "dkUpDiag",
        "wdDnDiag", "wdUpDiag", "dashDnDiag", "dashUpDiag", "diagCross", "smCheck", "lgCheck", "smGrid",
        "lgGrid", "dotGrid", "smConfetti", "lgConfetti", "horzBrick", "diagBrick", "solidDmnd", "openDmnd",
        "dotDmnd", "plaid", "sphere", "weave", "divot", "shingle", "wave", "trellis", "zigZag",
    ]
    run_data1 = [
        int(PatternType.Percent5), int(PatternType.Percent10), int(PatternType.Percent20),
        int(PatternType.Percent25), int(PatternType.Percent30), int(PatternType.Percent40),
        int(PatternType.Percent50), int(PatternType.Percent60), int(PatternType.Percent70),
        int(PatternType.Percent75), int(PatternType.Percent80), int(PatternType.Percent90),
        int(PatternType.Horizontal), int(PatternType.Vertical), int(PatternType.LightHorizontal),
        int(PatternType.LightVertical), int(PatternType.DarkHorizontal), int(PatternType.DarkVertical),
        int(PatternType.NarrowHorizontal), int(PatternType.NarrowVertical),
        int(PatternType.DashedHorizontal), int(PatternType.DashedVertical), int(PatternType.Cross),
        int(PatternType.DownwardDiagonal), int(PatternType.UpwardDiagonal),
        int(PatternType.LightDownwardDiagonal), int(PatternType.LightUpwardDiagonal),
        int(PatternType.DarkDownwardDiagonal), int(PatternType.DarkUpwardDiagonal),
        int(PatternType.WideDownwardDiagonal), int(PatternType.WideUpwardDiagonal),
        int(PatternType.DashedDownwardDiagonal), int(PatternType.DashedUpwardDiagonal),
        int(PatternType.DiagonalCross), int(PatternType.SmallCheckerBoard),
        int(PatternType.LargeCheckerBoard), int(PatternType.SmallGrid), int(PatternType.LargeGrid),
        int(PatternType.DottedGrid), int(PatternType.SmallConfetti), int(PatternType.LargeConfetti),
        int(PatternType.HorizontalBrick), int(PatternType.DiagonalBrick), int(PatternType.SolidDiamond),
        int(PatternType.OutlinedDiamond), int(PatternType.DottedDiamond), int(PatternType.Plaid),
        int(PatternType.Sphere), int(PatternType.Weave), int(PatternType.Divot), int(PatternType.Shingle),
        int(PatternType.Wave), int(PatternType.Trellis), int(PatternType.ZigZag),
    ]
    for run_index in range(len(run_data0)):
        __pattern_type_map.add_entry(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("tl", int(DmlRectangleAlignment.TopLeft)),
        ("t", int(DmlRectangleAlignment.Top)),
        ("tr", int(DmlRectangleAlignment.TopRight)),
        ("l", int(DmlRectangleAlignment.Left)),
        ("ctr", int(DmlRectangleAlignment.Center)),
        ("r", int(DmlRectangleAlignment.Right)),
        ("bl", int(DmlRectangleAlignment.BottomLeft)),
        ("b", int(DmlRectangleAlignment.Bottom)),
        ("br", int(DmlRectangleAlignment.BottomRight)),
        ("none", int(DmlRectangleAlignment.None_)),
    ):
        __rectangle_alignment_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("email", int(DmlCompressionState.Email)),
        ("screen", int(DmlCompressionState.Screen)),
        ("print", int(DmlCompressionState.Print)),
        ("hqprint", int(DmlCompressionState.HighQualityPrint)),
        ("none", int(DmlCompressionState.None_)),
    ):
        __compression_state_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("darken", int(DmlEffectBlendMode.Darken)),
        ("lighten", int(DmlEffectBlendMode.Lighten)),
        ("mult", int(DmlEffectBlendMode.Multiply)),
        ("over", int(DmlEffectBlendMode.Overlay)),
        ("screen", int(DmlEffectBlendMode.Screen)),
    ):
        __effect_blend_mode_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("darken", int(DmlPathFillMode.Darken)),
        ("darkenLess", int(DmlPathFillMode.DarkenLess)),
        ("lighten", int(DmlPathFillMode.Lighten)),
        ("lightenLess", int(DmlPathFillMode.LightenLess)),
        ("norm", int(DmlPathFillMode.Norm)),
        ("none", int(DmlPathFillMode.None_)),
    ):
        __path_fill_mode_map.add_entry(run_key, run_value)

    run_data0 = [
        "shdw1", "shdw10", "shdw11", "shdw12", "shdw13", "shdw14", "shdw15", "shdw16", "shdw17", "shdw18",
        "shdw19", "shdw2", "shdw20", "shdw3", "shdw4", "shdw5", "shdw6", "shdw7", "shdw8", "shdw9",
    ]
    run_data1 = [
        int(DmlPresetShadow.TopLeftDropShadow), int(DmlPresetShadow.TopLeftLargeDropShadow),
        int(DmlPresetShadow.BackLeftLongPerspectiveShadow),
        int(DmlPresetShadow.BackRightLongPerspectiveShadow), int(DmlPresetShadow.TopLeftDoubleDropShadow),
        int(DmlPresetShadow.BottomRightSmallDropShadow),
        int(DmlPresetShadow.FrontLeftLongPerspectiveShadow),
        int(DmlPresetShadow.FrontRightLongPerspectiveShadow), int(DmlPresetShadow.OuterBoxShadow3D),
        int(DmlPresetShadow.InnerBoxShadow3D), int(DmlPresetShadow.BackCenterPerspectiveShadow),
        int(DmlPresetShadow.TopRightDropShadow), int(DmlPresetShadow.FrontBottomShadow),
        int(DmlPresetShadow.BackLeftPerspectiveShadow), int(DmlPresetShadow.BackRightPerspectiveShadow),
        int(DmlPresetShadow.BottomLeftDropShadow), int(DmlPresetShadow.BottomRightDropShadow),
        int(DmlPresetShadow.FrontLeftPerspectiveShadow), int(DmlPresetShadow.FrontRightPerspectiveShadow),
        int(DmlPresetShadow.TopLeftSmallDropShadow),
    ]
    for run_index in range(len(run_data0)):
        __preset_shadow_map.add_entry(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("major", int(DmlFontCollectionIndex.Major)),
        ("minor", int(DmlFontCollectionIndex.Minor)),
        ("none", int(DmlFontCollectionIndex.None_)),
    ):
        __font_collection_index_map.add_entry(run_key, run_value)

    run_data0 = [
        "textArchDown", "textArchDownPour", "textArchUp", "textArchUpPour", "textButton", "textButtonPour",
        "textCascadeDown", "textCanUp", "textCanDown", "textCascadeUp", "textChevron",
        "textChevronInverted", "textCircle", "textCirclePour", "textCurveDown", "textCurveUp",
        "textDeflate", "textDeflateBottom", "textDeflateInflate", "textDeflateInflateDeflate",
        "textDeflateTop", "textDoubleWave1", "textFadeDown", "textFadeLeft", "textFadeRight", "textFadeUp",
        "textInflate", "textInflateBottom", "textInflateTop", "textNoShape", "textPlain", "textRingInside",
        "textRingOutside", "textSlantDown", "textSlantUp", "textStop", "textTriangle",
        "textTriangleInverted", "textWave1", "textWave2", "textWave4",
    ]
    run_data1 = [
        int(DmlTextShapeType.TextArchDown), int(DmlTextShapeType.TextArchDownPour),
        int(DmlTextShapeType.TextArchUp), int(DmlTextShapeType.TextArchUpPour),
        int(DmlTextShapeType.TextButton), int(DmlTextShapeType.TextButtonPour),
        int(DmlTextShapeType.TextCanDown), int(DmlTextShapeType.TextCanUp),
        int(DmlTextShapeType.TextCascadeDown), int(DmlTextShapeType.TextCascadeUp),
        int(DmlTextShapeType.TextChevron), int(DmlTextShapeType.TextChevronInverted),
        int(DmlTextShapeType.TextCircle), int(DmlTextShapeType.TextCirclePour),
        int(DmlTextShapeType.TextCurveDown), int(DmlTextShapeType.TextCurveUp),
        int(DmlTextShapeType.TextDeflate), int(DmlTextShapeType.TextDeflateBottom),
        int(DmlTextShapeType.TextDeflateInflate), int(DmlTextShapeType.TextDeflateInflateDeflate),
        int(DmlTextShapeType.TextDeflateTop), int(DmlTextShapeType.TextDoubleWave1),
        int(DmlTextShapeType.TextFadeDown), int(DmlTextShapeType.TextFadeLeft),
        int(DmlTextShapeType.TextFadeRight), int(DmlTextShapeType.TextFadeUp),
        int(DmlTextShapeType.TextInflate), int(DmlTextShapeType.TextInflateBottom),
        int(DmlTextShapeType.TextInflateTop), int(DmlTextShapeType.TextNoShape),
        int(DmlTextShapeType.TextPlain), int(DmlTextShapeType.TextRingInside),
        int(DmlTextShapeType.TextRingOutside), int(DmlTextShapeType.TextSlantDown),
        int(DmlTextShapeType.TextSlantUp), int(DmlTextShapeType.TextStop),
        int(DmlTextShapeType.TextTriangle), int(DmlTextShapeType.TextTriangleInverted),
        int(DmlTextShapeType.TextWave1), int(DmlTextShapeType.TextWave2), int(DmlTextShapeType.TextWave4),
    ]
    for run_index in range(len(run_data0)):
        __text_shape_type_map.add_entry(run_data0[run_index], run_data1[run_index])

    run_data0 = [
        "legacyObliqueTopLeft", "legacyObliqueTop", "legacyObliqueTopRight", "legacyObliqueLeft",
        "legacyObliqueFront", "legacyObliqueRight", "legacyObliqueBottomLeft", "legacyObliqueBottom",
        "legacyObliqueBottomRight", "legacyPerspectiveTopLeft", "legacyPerspectiveTop",
        "legacyPerspectiveTopRight", "legacyPerspectiveLeft", "legacyPerspectiveFront",
        "legacyPerspectiveRight", "legacyPerspectiveBottomLeft", "legacyPerspectiveBottom",
        "legacyPerspectiveBottomRight", "orthographicFront", "isometricTopUp", "isometricTopDown",
        "isometricBottomUp", "isometricBottomDown", "isometricLeftUp", "isometricLeftDown",
        "isometricRightUp", "isometricRightDown", "isometricOffAxis1Left", "isometricOffAxis1Right",
        "isometricOffAxis1Top", "isometricOffAxis2Left", "isometricOffAxis2Right", "isometricOffAxis2Top",
        "isometricOffAxis3Left", "isometricOffAxis3Right", "isometricOffAxis3Bottom",
        "isometricOffAxis4Left", "isometricOffAxis4Right", "isometricOffAxis4Bottom", "obliqueTopLeft",
        "obliqueTop", "obliqueTopRight", "obliqueLeft", "obliqueRight", "obliqueBottomLeft",
        "obliqueBottom", "obliqueBottomRight", "perspectiveFront", "perspectiveLeft", "perspectiveRight",
        "perspectiveAbove", "perspectiveBelow", "perspectiveAboveLeftFacing",
        "perspectiveAboveRightFacing", "perspectiveContrastingLeftFacing",
        "perspectiveContrastingRightFacing", "perspectiveHeroicLeftFacing", "perspectiveHeroicRightFacing",
        "perspectiveHeroicExtremeLeftFacing", "perspectiveHeroicExtremeRightFacing", "perspectiveRelaxed",
        "perspectiveRelaxedModerately",
    ]
    run_data1 = [
        int(DmlPresetCameraType.LegacyObliqueTopLeft), int(DmlPresetCameraType.LegacyObliqueTop),
        int(DmlPresetCameraType.LegacyObliqueTopRight), int(DmlPresetCameraType.LegacyObliqueLeft),
        int(DmlPresetCameraType.LegacyObliqueFront), int(DmlPresetCameraType.LegacyObliqueRight),
        int(DmlPresetCameraType.LegacyObliqueBottomLeft), int(DmlPresetCameraType.LegacyObliqueBottom),
        int(DmlPresetCameraType.LegacyObliqueBottomRight),
        int(DmlPresetCameraType.LegacyPerspectiveTopLeft), int(DmlPresetCameraType.LegacyPerspectiveTop),
        int(DmlPresetCameraType.LegacyPerspectiveTopRight), int(DmlPresetCameraType.LegacyPerspectiveLeft),
        int(DmlPresetCameraType.LegacyPerspectiveFront), int(DmlPresetCameraType.LegacyPerspectiveRight),
        int(DmlPresetCameraType.LegacyPerspectiveBottomLeft),
        int(DmlPresetCameraType.LegacyPerspectiveBottom),
        int(DmlPresetCameraType.LegacyPerspectiveBottomRight), int(DmlPresetCameraType.OrthographicFront),
        int(DmlPresetCameraType.IsometricTopUp), int(DmlPresetCameraType.IsometricTopDown),
        int(DmlPresetCameraType.IsometricBottomUp), int(DmlPresetCameraType.IsometricBottomDown),
        int(DmlPresetCameraType.IsometricLeftUp), int(DmlPresetCameraType.IsometricLeftDown),
        int(DmlPresetCameraType.IsometricRightUp), int(DmlPresetCameraType.IsometricRightDown),
        int(DmlPresetCameraType.IsometricOffAxis1Left), int(DmlPresetCameraType.IsometricOffAxis1Right),
        int(DmlPresetCameraType.IsometricOffAxis1Top), int(DmlPresetCameraType.IsometricOffAxis2Left),
        int(DmlPresetCameraType.IsometricOffAxis2Right), int(DmlPresetCameraType.IsometricOffAxis2Top),
        int(DmlPresetCameraType.IsometricOffAxis3Left), int(DmlPresetCameraType.IsometricOffAxis3Right),
        int(DmlPresetCameraType.IsometricOffAxis3Bottom), int(DmlPresetCameraType.IsometricOffAxis4Left),
        int(DmlPresetCameraType.IsometricOffAxis4Right), int(DmlPresetCameraType.IsometricOffAxis4Bottom),
        int(DmlPresetCameraType.ObliqueTopLeft), int(DmlPresetCameraType.ObliqueTop),
        int(DmlPresetCameraType.ObliqueTopRight), int(DmlPresetCameraType.ObliqueLeft),
        int(DmlPresetCameraType.ObliqueRight), int(DmlPresetCameraType.ObliqueBottomLeft),
        int(DmlPresetCameraType.ObliqueBottom), int(DmlPresetCameraType.ObliqueBottomRight),
        int(DmlPresetCameraType.PerspectiveFront), int(DmlPresetCameraType.PerspectiveLeft),
        int(DmlPresetCameraType.PerspectiveRight), int(DmlPresetCameraType.PerspectiveAbove),
        int(DmlPresetCameraType.PerspectiveBelow), int(DmlPresetCameraType.PerspectiveAboveLeftFacing),
        int(DmlPresetCameraType.PerspectiveAboveRightFacing),
        int(DmlPresetCameraType.PerspectiveContrastingLeftFacing),
        int(DmlPresetCameraType.PerspectiveContrastingRightFacing),
        int(DmlPresetCameraType.PerspectiveHeroicLeftFacing),
        int(DmlPresetCameraType.PerspectiveHeroicRightFacing),
        int(DmlPresetCameraType.PerspectiveHeroicExtremeLeftFacing),
        int(DmlPresetCameraType.PerspectiveHeroicExtremeRightFacing),
        int(DmlPresetCameraType.PerspectiveRelaxed), int(DmlPresetCameraType.PerspectiveRelaxedModerately),
    ]
    for run_index in range(len(run_data0)):
        __camera_type_map.add_entry(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("tl", int(DmlLightRigDirection.TopLeft)),
        ("t", int(DmlLightRigDirection.Top)),
        ("tr", int(DmlLightRigDirection.TopRight)),
        ("l", int(DmlLightRigDirection.Left)),
        ("r", int(DmlLightRigDirection.Right)),
        ("bl", int(DmlLightRigDirection.BottomLeft)),
        ("b", int(DmlLightRigDirection.Bottom)),
        ("br", int(DmlLightRigDirection.BottomRight)),
    ):
        __light_rig_direction_map.add_entry(run_key, run_value)

    run_data0 = [
        "legacyFlat1", "legacyFlat2", "legacyFlat3", "legacyFlat4", "legacyNormal1", "legacyNormal2",
        "legacyNormal3", "legacyNormal4", "legacyHarsh1", "legacyHarsh2", "legacyHarsh3", "legacyHarsh4",
        "threePt", "balanced", "soft", "harsh", "flood", "contrasting", "morning", "sunrise", "sunset",
        "chilly", "freezing", "flat", "twoPt", "glow", "brightRoom",
    ]
    run_data1 = [
        int(DmlLightRigType.LegacyFlat1), int(DmlLightRigType.LegacyFlat2),
        int(DmlLightRigType.LegacyFlat3), int(DmlLightRigType.LegacyFlat4),
        int(DmlLightRigType.LegacyNormal1), int(DmlLightRigType.LegacyNormal2),
        int(DmlLightRigType.LegacyNormal3), int(DmlLightRigType.LegacyNormal4),
        int(DmlLightRigType.LegacyHarsh1), int(DmlLightRigType.LegacyHarsh2),
        int(DmlLightRigType.LegacyHarsh3), int(DmlLightRigType.LegacyHarsh4), int(DmlLightRigType.ThreePt),
        int(DmlLightRigType.Balanced), int(DmlLightRigType.Soft), int(DmlLightRigType.Harsh),
        int(DmlLightRigType.Flood), int(DmlLightRigType.Contrasting), int(DmlLightRigType.Morning),
        int(DmlLightRigType.Sunrise), int(DmlLightRigType.Sunset), int(DmlLightRigType.Chilly),
        int(DmlLightRigType.Freezing), int(DmlLightRigType.Flat), int(DmlLightRigType.TwoPt),
        int(DmlLightRigType.Glow), int(DmlLightRigType.BrightRoom),
    ]
    for run_index in range(len(run_data0)):
        __light_rig_type_map.add_entry(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("legacyMatte", int(DmlPresetMaterialType.LegacyMatte)),
        ("legacyPlastic", int(DmlPresetMaterialType.LegacyPlastic)),
        ("legacyMetal", int(DmlPresetMaterialType.LegacyMetal)),
        ("legacyWireframe", int(DmlPresetMaterialType.LegacyWireframe)),
        ("matte", int(DmlPresetMaterialType.Matte)),
        ("plastic", int(DmlPresetMaterialType.Plastic)),
        ("metal", int(DmlPresetMaterialType.Metal)),
        ("warmMatte", int(DmlPresetMaterialType.WarmMatte)),
        ("translucentPowder", int(DmlPresetMaterialType.TranslucentPowder)),
        ("powder", int(DmlPresetMaterialType.Powder)),
        ("dkEdge", int(DmlPresetMaterialType.DarkEdge)),
        ("softEdge", int(DmlPresetMaterialType.SoftEdge)),
        ("clear", int(DmlPresetMaterialType.Clear)),
        ("flat", int(DmlPresetMaterialType.Flat)),
        ("softmetal", int(DmlPresetMaterialType.SoftMetal)),
    ):
        __preset_material_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("relaxedInset", int(DmlBevelPresetType.RelaxedInset)),
        ("circle", int(DmlBevelPresetType.Circle)),
        ("slope", int(DmlBevelPresetType.Slope)),
        ("cross", int(DmlBevelPresetType.Cross)),
        ("angle", int(DmlBevelPresetType.Angle)),
        ("softRound", int(DmlBevelPresetType.SoftRound)),
        ("convex", int(DmlBevelPresetType.Convex)),
        ("coolSlant", int(DmlBevelPresetType.CoolSlant)),
        ("divot", int(DmlBevelPresetType.Divot)),
        ("riblet", int(DmlBevelPresetType.Riblet)),
        ("hardEdge", int(DmlBevelPresetType.HardEdge)),
        ("artDeco", int(DmlBevelPresetType.ArtDeco)),
    ):
        __bevel_preset_type_map.add_entry(run_key, run_value)

    run_data0 = [
        "alphaLcParenBoth", "alphaUcParenBoth", "alphaLcParenR", "alphaUcParenR", "alphaLcPeriod",
        "alphaUcPeriod", "arabicParenBoth", "arabicParenR", "arabicPeriod", "arabicPlain",
        "romanLcParenBoth", "romanUcParenBoth", "romanLcParenR", "romanUcParenR", "romanLcPeriod",
        "romanUcPeriod", "circleNumDbPlain", "circleNumWdBlackPlain", "circleNumWdWhitePlain",
        "arabicDbPeriod", "arabicDbPlain", "ea1ChsPeriod", "ea1ChsPlain", "ea1ChtPeriod", "ea1ChtPlain",
        "ea1JpnChsDbPeriod", "ea1JpnKorPlain", "ea1JpnKorPeriod", "arabic1Minus", "arabic2Minus",
        "hebrew2Minus", "thaiAlphaPeriod", "thaiAlphaParenR", "thaiAlphaParenBoth", "thaiNumPeriod",
        "thaiNumParenR", "thaiNumParenBoth", "hindiAlphaPeriod", "hindiNumPeriod", "hindiNumParenR",
        "hindiAlpha1Period",
    ]
    run_data1 = [
        int(DmlTextBulletType.AlphaLcParenBoth), int(DmlTextBulletType.AlphaUcParenBoth),
        int(DmlTextBulletType.AlphaLcParenR), int(DmlTextBulletType.AlphaUcParenR),
        int(DmlTextBulletType.AlphaLcPeriod), int(DmlTextBulletType.AlphaUcPeriod),
        int(DmlTextBulletType.ArabicParenBoth), int(DmlTextBulletType.ArabicParenR),
        int(DmlTextBulletType.ArabicPeriod), int(DmlTextBulletType.ArabicPlain),
        int(DmlTextBulletType.RomanLcParenBoth), int(DmlTextBulletType.RomanUcParenBoth),
        int(DmlTextBulletType.RomanLcParenR), int(DmlTextBulletType.RomanUcParenR),
        int(DmlTextBulletType.RomanLcPeriod), int(DmlTextBulletType.RomanUcPeriod),
        int(DmlTextBulletType.CircleNumDbPlain), int(DmlTextBulletType.CircleNumWdBlackPlain),
        int(DmlTextBulletType.CircleNumWdWhitePlain), int(DmlTextBulletType.ArabicDbPeriod),
        int(DmlTextBulletType.ArabicDbPlain), int(DmlTextBulletType.Ea1ChsPeriod),
        int(DmlTextBulletType.Ea1ChsPlain), int(DmlTextBulletType.Ea1ChtPeriod),
        int(DmlTextBulletType.Ea1ChtPlain), int(DmlTextBulletType.Ea1JpnChsDbPeriod),
        int(DmlTextBulletType.Ea1JpnKorPlain), int(DmlTextBulletType.Ea1JpnKorPeriod),
        int(DmlTextBulletType.Arabic1Minus), int(DmlTextBulletType.Arabic2Minus),
        int(DmlTextBulletType.Hebrew2Minus), int(DmlTextBulletType.ThaiAlphaPeriod),
        int(DmlTextBulletType.ThaiAlphaParenR), int(DmlTextBulletType.ThaiAlphaParenBoth),
        int(DmlTextBulletType.ThaiNumPeriod), int(DmlTextBulletType.ThaiNumParenR),
        int(DmlTextBulletType.ThaiNumParenBoth), int(DmlTextBulletType.HindiAlphaPeriod),
        int(DmlTextBulletType.HindiNumPeriod), int(DmlTextBulletType.HindiNumParenR),
        int(DmlTextBulletType.HindiAlpha1Period),
    ]
    for run_index in range(len(run_data0)):
        __text_bullet_type_map.add_entry(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("ctr", int(TabAlignment.Center)),
        ("dec", int(TabAlignment.Decimal)),
        ("l", int(TabAlignment.Left)),
        ("r", int(TabAlignment.Right)),
    ):
        __tab_alignment_map.add_entry(run_key, run_value)

    for run_key, run_value in (
        ("accentBorderCallout1", int(ShapeType.AccentBorderCallout1)),
        ("accentBorderCallout2", int(ShapeType.AccentBorderCallout2)),
        ("accentBorderCallout3", int(ShapeType.AccentBorderCallout3)),
    ):
        __preset_to_shape_type_map.add(run_key, run_value)

    for run_key, run_value in (("sib", int(EffectDagType.Sibling)), ("tree", int(EffectDagType.Tree))):
        __effect_dag_type_map.add_entry(run_key, run_value)

    run_data0 = [
        "accentCallout1", "accentCallout2", "accentCallout3", "actionButtonBackPrevious",
        "actionButtonBeginning", "actionButtonBlank", "actionButtonDocument", "actionButtonEnd",
        "actionButtonForwardNext", "actionButtonHelp", "actionButtonHome", "actionButtonInformation",
        "actionButtonMovie", "actionButtonReturn", "actionButtonSound", "bentConnector2", "bentConnector3",
        "bentConnector4", "bentConnector5", "bevel", "borderCallout1", "borderCallout2", "borderCallout3",
        "bracePair", "bracketPair", "callout1", "callout2", "callout3", "can", "chevron", "cloudCallout",
        "cube", "curvedConnector2", "curvedConnector3", "curvedConnector4", "curvedConnector5",
        "curvedDownArrow", "curvedLeftArrow", "curvedRightArrow", "curvedUpArrow", "diamond", "donut",
        "doubleWave", "downArrow", "downArrowCallout", "ellipse", "ellipseRibbon", "ellipseRibbon2",
        "flowChartAlternateProcess", "flowChartCollate", "flowChartConnector", "flowChartDecision",
        "flowChartDelay", "flowChartDisplay", "flowChartDocument", "flowChartExtract",
        "flowChartInputOutput", "flowChartInternalStorage", "flowChartMagneticDisk",
        "flowChartMagneticDrum", "flowChartMagneticTape", "flowChartManualInput",
        "flowChartManualOperation", "flowChartMerge", "flowChartMultidocument", "flowChartOfflineStorage",
        "flowChartOffpageConnector", "flowChartOnlineStorage", "flowChartOr", "flowChartPredefinedProcess",
        "flowChartPreparation", "flowChartProcess", "flowChartPunchedCard", "flowChartPunchedTape",
        "flowChartSort", "flowChartSummingJunction", "flowChartTerminator", "foldedCorner", "hexagon",
        "homePlate", "horizontalScroll", "irregularSeal1", "irregularSeal2", "leftArrow",
        "leftArrowCallout", "leftBrace", "leftBracket", "leftRightArrow", "leftRightArrowCallout",
        "lightningBolt", "line", "moon", "noSmoking", "notchedRightArrow", "octagon", "parallelogram",
        "pentagon", "plaque", "plus", "rect", "ribbon", "ribbon2", "rightArrow", "rightArrowCallout",
        "rightBrace", "rightBracket", "smileyFace", "star16", "star32", "star4", "star8",
        "straightConnector1", "stripedRightArrow", "sun", "triangle", "upArrow", "upArrowCallout",
        "upDownArrow", "upDownArrowCallout", "verticalScroll", "wave", "wedgeEllipseCallout",
        "wedgeRectCallout", "wedgeRoundRectCallout", "roundRect", "rtTriangle",
    ]
    run_data1 = [
        int(ShapeType.AccentCallout1), int(ShapeType.AccentCallout2), int(ShapeType.AccentCallout3),
        int(ShapeType.ActionButtonBackPrevious), int(ShapeType.ActionButtonBeginning),
        int(ShapeType.ActionButtonBlank), int(ShapeType.ActionButtonDocument),
        int(ShapeType.ActionButtonEnd), int(ShapeType.ActionButtonForwardNext),
        int(ShapeType.ActionButtonHelp), int(ShapeType.ActionButtonHome),
        int(ShapeType.ActionButtonInformation), int(ShapeType.ActionButtonMovie),
        int(ShapeType.ActionButtonReturn), int(ShapeType.ActionButtonSound), int(ShapeType.BentConnector2),
        int(ShapeType.BentConnector3), int(ShapeType.BentConnector4), int(ShapeType.BentConnector5),
        int(ShapeType.Bevel), int(ShapeType.BorderCallout1), int(ShapeType.BorderCallout2),
        int(ShapeType.BorderCallout3), int(ShapeType.BracePair), int(ShapeType.BracketPair),
        int(ShapeType.Callout1), int(ShapeType.Callout2), int(ShapeType.Callout3), int(ShapeType.Can),
        int(ShapeType.Chevron), int(ShapeType.CloudCallout), int(ShapeType.Cube),
        int(ShapeType.CurvedConnector2), int(ShapeType.CurvedConnector3), int(ShapeType.CurvedConnector4),
        int(ShapeType.CurvedConnector5), int(ShapeType.CurvedDownArrow), int(ShapeType.CurvedLeftArrow),
        int(ShapeType.CurvedRightArrow), int(ShapeType.CurvedUpArrow), int(ShapeType.Diamond),
        int(ShapeType.Donut), int(ShapeType.DoubleWave), int(ShapeType.DownArrow),
        int(ShapeType.DownArrowCallout), int(ShapeType.Ellipse), int(ShapeType.EllipseRibbon),
        int(ShapeType.EllipseRibbon2), int(ShapeType.FlowChartAlternateProcess),
        int(ShapeType.FlowChartCollate), int(ShapeType.FlowChartConnector),
        int(ShapeType.FlowChartDecision), int(ShapeType.FlowChartDelay), int(ShapeType.FlowChartDisplay),
        int(ShapeType.FlowChartDocument), int(ShapeType.FlowChartExtract),
        int(ShapeType.FlowChartInputOutput), int(ShapeType.FlowChartInternalStorage),
        int(ShapeType.FlowChartMagneticDisk), int(ShapeType.FlowChartMagneticDrum),
        int(ShapeType.FlowChartMagneticTape), int(ShapeType.FlowChartManualInput),
        int(ShapeType.FlowChartManualOperation), int(ShapeType.FlowChartMerge),
        int(ShapeType.FlowChartMultidocument), int(ShapeType.FlowChartOfflineStorage),
        int(ShapeType.FlowChartOffpageConnector), int(ShapeType.FlowChartOnlineStorage),
        int(ShapeType.FlowChartOr), int(ShapeType.FlowChartPredefinedProcess),
        int(ShapeType.FlowChartPreparation), int(ShapeType.FlowChartProcess),
        int(ShapeType.FlowChartPunchedCard), int(ShapeType.FlowChartPunchedTape),
        int(ShapeType.FlowChartSort), int(ShapeType.FlowChartSummingJunction),
        int(ShapeType.FlowChartTerminator), int(ShapeType.FoldedCorner), int(ShapeType.Hexagon),
        int(ShapeType.HomePlate), int(ShapeType.HorizontalScroll), int(ShapeType.IrregularSeal1),
        int(ShapeType.IrregularSeal2), int(ShapeType.LeftArrow), int(ShapeType.LeftArrowCallout),
        int(ShapeType.LeftBrace), int(ShapeType.LeftBracket), int(ShapeType.LeftRightArrow),
        int(ShapeType.LeftRightArrowCallout), int(ShapeType.LightningBolt), int(ShapeType.Line),
        int(ShapeType.Moon), int(ShapeType.NoSmoking), int(ShapeType.NotchedRightArrow),
        int(ShapeType.Octagon), int(ShapeType.Parallelogram), int(ShapeType.Pentagon),
        int(ShapeType.Plaque), int(ShapeType.Plus), int(ShapeType.Rectangle), int(ShapeType.Ribbon),
        int(ShapeType.Ribbon2), int(ShapeType.Arrow), int(ShapeType.RightArrowCallout),
        int(ShapeType.RightBrace), int(ShapeType.RightBracket), int(ShapeType.SmileyFace),
        int(ShapeType.Seal16), int(ShapeType.Seal32), int(ShapeType.Seal4), int(ShapeType.Seal8),
        int(ShapeType.StraightConnector1), int(ShapeType.StripedRightArrow), int(ShapeType.Sun),
        int(ShapeType.Triangle), int(ShapeType.UpArrow), int(ShapeType.UpArrowCallout),
        int(ShapeType.UpDownArrow), int(ShapeType.UpDownArrowCallout), int(ShapeType.VerticalScroll),
        int(ShapeType.Wave), int(ShapeType.WedgeEllipseCallout), int(ShapeType.WedgeRectCallout),
        int(ShapeType.WedgeRRectCallout), int(ShapeType.RoundRectangle), int(ShapeType.RightTriangle),
    ]
    for run_index in range(len(run_data0)):
        __preset_to_shape_type_map.add(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        ("quadArrowCallout", int(ShapeType.QuadArrowCallout)),
        ("quadArrow", int(ShapeType.QuadArrow)),
        ("leftUpArrow", int(ShapeType.LeftUpArrow)),
        ("bentArrow", int(ShapeType.BentArrow)),
        ("bentUpArrow", int(ShapeType.BentUpArrow)),
        ("star5", int(ShapeType.Star)),
        ("uturnArrow", int(ShapeType.UturnArrow)),
        ("trapezoid", int(ShapeType.Trapezoid)),
        ("leftRightUpArrow", int(ShapeType.LeftRightUpArrow)),
        ("heart", int(ShapeType.Heart)),
        ("circularArrow", int(ShapeType.CircularArrow)),
        ("blockArc", int(ShapeType.BlockArc)),
        ("arc", int(ShapeType.Arc)),
    ):
        __preset_to_shape_type_map.add(run_key, run_value)

    run_data0 = [
        "heptagon", "cloud", "star6", "star7", "star10", "star12", "star24", "swooshArrow", "teardrop",
        "squareTabs", "plaqueTabs", "pie", "pieWedge", "lineInv", "mathDivide", "mathEqual", "mathMinus",
        "mathMultiply", "mathNotEqual", "mathPlus", "nonIsoscelesTrapezoid", "leftRightCircularArrow",
        "leftRightRibbon", "leftCircularArrow", "frame", "funnel", "gear6", "gear9", "halfFrame",
        "decagon", "diagStripe", "dodecagon", "corner", "cornerTabs", "chord", "chartPlus", "chartStar",
        "chartX", "snip1Rect", "snip2DiagRect", "snip2SameRect", "snipRoundRect", "round1Rect",
        "round2DiagRect", "round2SameRect",
    ]
    run_data1 = [
        int(ShapeType.Heptagon), int(ShapeType.Cloud), int(ShapeType.Seal6), int(ShapeType.Seal7),
        int(ShapeType.Seal10), int(ShapeType.Seal12), int(ShapeType.Seal24), int(ShapeType.SwooshArrow),
        int(ShapeType.Teardrop), int(ShapeType.SquareTabs), int(ShapeType.PlaqueTabs), int(ShapeType.Pie),
        int(ShapeType.WedgePie), int(ShapeType.InverseLine), int(ShapeType.MathDivide),
        int(ShapeType.MathEqual), int(ShapeType.MathMinus), int(ShapeType.MathMultiply),
        int(ShapeType.MathNotEqual), int(ShapeType.MathPlus), int(ShapeType.NonIsoscelesTrapezoid),
        int(ShapeType.LeftRightCircularArrow), int(ShapeType.LeftRightRibbon),
        int(ShapeType.LeftCircularArrow), int(ShapeType.Frame), int(ShapeType.Funnel),
        int(ShapeType.Gear6), int(ShapeType.Gear9), int(ShapeType.HalfFrame), int(ShapeType.Decagon),
        int(ShapeType.DiagonalStripe), int(ShapeType.Dodecagon), int(ShapeType.Corner),
        int(ShapeType.CornerTabs), int(ShapeType.Chord), int(ShapeType.ChartPlus),
        int(ShapeType.ChartStar), int(ShapeType.ChartX), int(ShapeType.SingleCornerSnipped),
        int(ShapeType.DiagonalCornersSnipped), int(ShapeType.TopCornersSnipped),
        int(ShapeType.TopCornersOneRoundedOneSnipped), int(ShapeType.SingleCornerRounded),
        int(ShapeType.DiagonalCornersRounded), int(ShapeType.TopCornersRounded),
    ]
    for run_index in range(len(run_data0)):
        __preset_to_shape_type_map.add(run_data0[run_index], run_data1[run_index])

    run_data0 = [
        int(ShapeType.AccentBorderCallout1), int(ShapeType.AccentBorderCallout2),
        int(ShapeType.AccentBorderCallout3), int(ShapeType.AccentCallout1), int(ShapeType.AccentCallout2),
        int(ShapeType.AccentCallout3), int(ShapeType.ActionButtonBackPrevious),
        int(ShapeType.ActionButtonBeginning), int(ShapeType.ActionButtonBlank),
        int(ShapeType.ActionButtonDocument), int(ShapeType.ActionButtonEnd),
        int(ShapeType.ActionButtonForwardNext), int(ShapeType.ActionButtonHelp),
        int(ShapeType.ActionButtonHome), int(ShapeType.ActionButtonInformation),
        int(ShapeType.ActionButtonMovie), int(ShapeType.ActionButtonReturn),
        int(ShapeType.ActionButtonSound), int(ShapeType.Arc),
    ]
    run_data1 = [
        "accentBorderCallout1", "accentBorderCallout2", "accentBorderCallout3", "accentCallout1",
        "accentCallout2", "accentCallout3", "actionButtonBackPrevious", "actionButtonBeginning",
        "actionButtonBlank", "actionButtonDocument", "actionButtonEnd", "actionButtonForwardNext",
        "actionButtonHelp", "actionButtonHome", "actionButtonInformation", "actionButtonMovie",
        "actionButtonReturn", "actionButtonSound", "arc",
    ]
    for run_index in range(len(run_data0)):
        __shape_type_to_preset_map.add(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        (int(ShapeType.ThickArrow), "rightArrow"),
        (int(ShapeType.Arrow), "rightArrow"),
        (int(ShapeType.BentArrow), "bentArrow"),
        (int(ShapeType.BentConnector2), "bentConnector2"),
        (int(ShapeType.BentConnector3), "bentConnector3"),
        (int(ShapeType.BentConnector4), "bentConnector4"),
        (int(ShapeType.BentConnector5), "bentConnector5"),
        (int(ShapeType.BentUpArrow), "bentUpArrow"),
        (int(ShapeType.Bevel), "bevel"),
        (int(ShapeType.BlockArc), "blockArc"),
        (int(ShapeType.BorderCallout1), "borderCallout1"),
        (int(ShapeType.BorderCallout90), "borderCallout1"),
        (int(ShapeType.AccentBorderCallout90), "borderCallout1"),
        (int(ShapeType.BorderCallout2), "borderCallout2"),
        (int(ShapeType.BorderCallout3), "borderCallout3"),
        (int(ShapeType.BracePair), "bracePair"),
        (int(ShapeType.BracketPair), "bracketPair"),
    ):
        __shape_type_to_preset_map.add(run_key, run_value)

    run_data0 = [
        int(ShapeType.Callout1), int(ShapeType.Callout90), int(ShapeType.AccentCallout90),
        int(ShapeType.Callout2), int(ShapeType.Callout3), int(ShapeType.Can), int(ShapeType.Chevron),
        int(ShapeType.CircularArrow), int(ShapeType.CloudCallout), int(ShapeType.Cube),
        int(ShapeType.CurvedConnector2), int(ShapeType.CurvedConnector3), int(ShapeType.CurvedConnector4),
        int(ShapeType.CurvedConnector5), int(ShapeType.CurvedDownArrow), int(ShapeType.CurvedLeftArrow),
        int(ShapeType.CurvedRightArrow), int(ShapeType.CurvedUpArrow), int(ShapeType.Diamond),
        int(ShapeType.Donut), int(ShapeType.DoubleWave), int(ShapeType.DownArrow),
        int(ShapeType.DownArrowCallout), int(ShapeType.Ellipse), int(ShapeType.EllipseRibbon),
        int(ShapeType.EllipseRibbon2), int(ShapeType.FlowChartAlternateProcess),
        int(ShapeType.FlowChartCollate), int(ShapeType.FlowChartConnector),
        int(ShapeType.FlowChartDecision), int(ShapeType.FlowChartDelay), int(ShapeType.FlowChartDisplay),
        int(ShapeType.FlowChartDocument), int(ShapeType.FlowChartExtract),
        int(ShapeType.FlowChartInputOutput), int(ShapeType.FlowChartInternalStorage),
        int(ShapeType.FlowChartMagneticDisk), int(ShapeType.FlowChartMagneticDrum),
        int(ShapeType.FlowChartMagneticTape), int(ShapeType.FlowChartManualInput),
        int(ShapeType.FlowChartManualOperation), int(ShapeType.FlowChartMerge),
        int(ShapeType.FlowChartMultidocument), int(ShapeType.FlowChartOfflineStorage),
        int(ShapeType.FlowChartOffpageConnector), int(ShapeType.FlowChartOnlineStorage),
        int(ShapeType.FlowChartOr), int(ShapeType.FlowChartPredefinedProcess),
        int(ShapeType.FlowChartPreparation), int(ShapeType.FlowChartProcess),
        int(ShapeType.FlowChartPunchedCard), int(ShapeType.FlowChartPunchedTape),
        int(ShapeType.FlowChartSort), int(ShapeType.FlowChartSummingJunction),
        int(ShapeType.FlowChartTerminator), int(ShapeType.FoldedCorner), int(ShapeType.Heart),
        int(ShapeType.Hexagon), int(ShapeType.HomePlate), int(ShapeType.HorizontalScroll),
        int(ShapeType.IrregularSeal1), int(ShapeType.IrregularSeal2), int(ShapeType.LeftArrow),
        int(ShapeType.LeftArrowCallout), int(ShapeType.LeftBrace), int(ShapeType.LeftBracket),
        int(ShapeType.LeftRightArrow), int(ShapeType.LeftRightArrowCallout),
        int(ShapeType.LeftRightUpArrow), int(ShapeType.LeftUpArrow), int(ShapeType.LightningBolt),
        int(ShapeType.Line), int(ShapeType.Moon), int(ShapeType.NoSmoking),
        int(ShapeType.NotchedRightArrow), int(ShapeType.Octagon), int(ShapeType.Parallelogram),
        int(ShapeType.Pentagon), int(ShapeType.Plaque), int(ShapeType.Plus), int(ShapeType.QuadArrow),
        int(ShapeType.QuadArrowCallout), int(ShapeType.Rectangle), int(ShapeType.Ribbon),
        int(ShapeType.Ribbon2), int(ShapeType.RightArrowCallout), int(ShapeType.RightBrace),
        int(ShapeType.RightBracket), int(ShapeType.RoundRectangle), int(ShapeType.RightTriangle),
        int(ShapeType.SmileyFace), int(ShapeType.Star), int(ShapeType.StraightConnector1),
        int(ShapeType.StripedRightArrow), int(ShapeType.Sun), int(ShapeType.Seal), int(ShapeType.Seal4),
        int(ShapeType.Seal8), int(ShapeType.Seal16), int(ShapeType.Seal24), int(ShapeType.Seal32),
    ]
    run_data1 = [
        "callout1", "callout1", "callout1", "callout2", "callout3", "can", "chevron", "circularArrow",
        "cloudCallout", "cube", "curvedConnector2", "curvedConnector3", "curvedConnector4",
        "curvedConnector5", "curvedDownArrow", "curvedLeftArrow", "curvedRightArrow", "curvedUpArrow",
        "diamond", "donut", "doubleWave", "downArrow", "downArrowCallout", "ellipse", "ellipseRibbon",
        "ellipseRibbon2", "flowChartAlternateProcess", "flowChartCollate", "flowChartConnector",
        "flowChartDecision", "flowChartDelay", "flowChartDisplay", "flowChartDocument", "flowChartExtract",
        "flowChartInputOutput", "flowChartInternalStorage", "flowChartMagneticDisk",
        "flowChartMagneticDrum", "flowChartMagneticTape", "flowChartManualInput",
        "flowChartManualOperation", "flowChartMerge", "flowChartMultidocument", "flowChartOfflineStorage",
        "flowChartOffpageConnector", "flowChartOnlineStorage", "flowChartOr", "flowChartPredefinedProcess",
        "flowChartPreparation", "flowChartProcess", "flowChartPunchedCard", "flowChartPunchedTape",
        "flowChartSort", "flowChartSummingJunction", "flowChartTerminator", "foldedCorner", "heart",
        "hexagon", "homePlate", "horizontalScroll", "irregularSeal1", "irregularSeal2", "leftArrow",
        "leftArrowCallout", "leftBrace", "leftBracket", "leftRightArrow", "leftRightArrowCallout",
        "leftRightUpArrow", "leftUpArrow", "lightningBolt", "line", "moon", "noSmoking",
        "notchedRightArrow", "octagon", "parallelogram", "pentagon", "plaque", "plus", "quadArrow",
        "quadArrowCallout", "rect", "ribbon", "ribbon2", "rightArrowCallout", "rightBrace", "rightBracket",
        "roundRect", "rtTriangle", "smileyFace", "star5", "straightConnector1", "stripedRightArrow", "sun",
        "star16", "star4", "star8", "star16", "star24", "star32",
    ]
    for run_index in range(len(run_data0)):
        __shape_type_to_preset_map.add(run_data0[run_index], run_data1[run_index])

    for run_key, run_value in (
        (int(ShapeType.Trapezoid), "trapezoid"),
        (int(ShapeType.Triangle), "triangle"),
        (int(ShapeType.UpArrow), "upArrow"),
        (int(ShapeType.UpArrowCallout), "upArrowCallout"),
        (int(ShapeType.UpDownArrow), "upDownArrow"),
        (int(ShapeType.UpDownArrowCallout), "upDownArrowCallout"),
        (int(ShapeType.UturnArrow), "uturnArrow"),
        (int(ShapeType.VerticalScroll), "verticalScroll"),
        (int(ShapeType.Wave), "wave"),
        (int(ShapeType.WedgeEllipseCallout), "wedgeEllipseCallout"),
        (int(ShapeType.WedgeRectCallout), "wedgeRectCallout"),
        (int(ShapeType.WedgeRRectCallout), "wedgeRoundRectCallout"),
        (int(ShapeType.Balloon), "wedgeRoundRectCallout"),
    ):
        __shape_type_to_preset_map.add(run_key, run_value)

    run_data0 = [
        int(ShapeType.Heptagon), int(ShapeType.Cloud), int(ShapeType.Seal6), int(ShapeType.Seal7),
        int(ShapeType.Seal10), int(ShapeType.Seal12), int(ShapeType.SwooshArrow), int(ShapeType.Teardrop),
        int(ShapeType.SquareTabs), int(ShapeType.PlaqueTabs), int(ShapeType.Pie), int(ShapeType.WedgePie),
        int(ShapeType.InverseLine), int(ShapeType.MathDivide), int(ShapeType.MathEqual),
        int(ShapeType.MathMinus), int(ShapeType.MathMultiply), int(ShapeType.MathNotEqual),
        int(ShapeType.MathPlus), int(ShapeType.NonIsoscelesTrapezoid),
        int(ShapeType.LeftRightCircularArrow), int(ShapeType.LeftRightRibbon),
        int(ShapeType.LeftCircularArrow), int(ShapeType.Frame), int(ShapeType.Funnel),
        int(ShapeType.Gear6), int(ShapeType.Gear9), int(ShapeType.HalfFrame), int(ShapeType.Decagon),
        int(ShapeType.DiagonalStripe), int(ShapeType.Dodecagon), int(ShapeType.Corner),
        int(ShapeType.CornerTabs), int(ShapeType.Chord), int(ShapeType.ChartPlus),
        int(ShapeType.ChartStar), int(ShapeType.ChartX), int(ShapeType.SingleCornerSnipped),
        int(ShapeType.TopCornersSnipped), int(ShapeType.DiagonalCornersSnipped),
        int(ShapeType.TopCornersOneRoundedOneSnipped), int(ShapeType.SingleCornerRounded),
        int(ShapeType.TopCornersRounded), int(ShapeType.DiagonalCornersRounded),
    ]
    run_data1 = [
        "heptagon", "cloud", "star6", "star7", "star10", "star12", "swooshArrow", "teardrop", "squareTabs",
        "plaqueTabs", "pie", "pieWedge", "lineInv", "mathDivide", "mathEqual", "mathMinus", "mathMultiply",
        "mathNotEqual", "mathPlus", "nonIsoscelesTrapezoid", "leftRightCircularArrow", "leftRightRibbon",
        "leftCircularArrow", "frame", "funnel", "gear6", "gear9", "halfFrame", "decagon", "diagStripe",
        "dodecagon", "corner", "cornerTabs", "chord", "chartPlus", "chartStar", "chartX", "snip1Rect",
        "snip2SameRect", "snip2DiagRect", "snipRoundRect", "round1Rect", "round2SameRect",
        "round2DiagRect",
    ]
    for run_index in range(len(run_data0)):
        __shape_type_to_preset_map.add(run_data0[run_index], run_data1[run_index])

    run_data0 = [
    24, 25, 26, 27, 28, 29, 30, 31, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148,
    149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167,
    168, 169, 170, 171, 172, 173, 174, 175,
]
    run_data1 = [
    2, 3, 4, 41, 22, 14, 41, 10, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 40,
    21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 20, 41,
]
    for run_index in range(len(run_data0)):
        __shape_type_to_preset_text_wrap_type_map.add(run_data0[run_index], run_data1[run_index])


_static_init()