from __future__ import annotations
from aspose.words_foss.model.text.underline import Underline
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization import DmlCapitalization
    from aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate import DmlCompressionState
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode import DmlEffectBlendMode
    from aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment import DmlFontAlignment
    from aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex import DmlFontCollectionIndex
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode import DmlPathFillMode
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetcameratype import DmlPresetCameraType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlpresetshadow import DmlPresetShadow
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.shapetextorientation import ShapeTextOrientation
    from aspose.words_foss.model.text.paragraphalignment import ParagraphAlignment
    from aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype import DmlTextAnchoringType
    from aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype import DmlTextHorizontalOverflowType
    from aspose.words_foss.model.drawing.core.dml.text.dmltextstrike import DmlTextStrike
    from aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype import DmlTextVerticalOverflowType
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    DmlCapitalization = _lazy_import(globals(), 'DmlCapitalization', 'aspose.words_foss.model.drawing.core.dml.text.dmlcapitalization', 'DmlCapitalization')
    DmlCompressionState = _lazy_import(globals(), 'DmlCompressionState', 'aspose.words_foss.model.drawing.core.dml.fills.dmlcompressionstate', 'DmlCompressionState')
    DmlEffectBlendMode = _lazy_import(globals(), 'DmlEffectBlendMode', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffectblendmode', 'DmlEffectBlendMode')
    DmlFontAlignment = _lazy_import(globals(), 'DmlFontAlignment', 'aspose.words_foss.model.drawing.core.dml.text.dmlfontalignment', 'DmlFontAlignment')
    DmlFontCollectionIndex = _lazy_import(globals(), 'DmlFontCollectionIndex', 'aspose.words_foss.model.drawing.core.dml.styles.dmlfontcollectionindex', 'DmlFontCollectionIndex')
    DmlPathFillMode = _lazy_import(globals(), 'DmlPathFillMode', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode', 'DmlPathFillMode')
    PatternType = _lazy_import(globals(), 'PatternType', 'aspose.words_foss.model.drawing.patterntype', 'PatternType')
    DmlPresetCameraType = _lazy_import(globals(), 'DmlPresetCameraType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetcameratype', 'DmlPresetCameraType')
    DmlPresetShadow = _lazy_import(globals(), 'DmlPresetShadow', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlpresetshadow', 'DmlPresetShadow')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    ShapeTextOrientation = _lazy_import(globals(), 'ShapeTextOrientation', 'aspose.words_foss.model.drawing.shapetextorientation', 'ShapeTextOrientation')
    ParagraphAlignment = _lazy_import(globals(), 'ParagraphAlignment', 'aspose.words_foss.model.text.paragraphalignment', 'ParagraphAlignment')
    DmlTextAnchoringType = _lazy_import(globals(), 'DmlTextAnchoringType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextanchoringtype', 'DmlTextAnchoringType')
    DmlTextHorizontalOverflowType = _lazy_import(globals(), 'DmlTextHorizontalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltexthorizontaloverflowtype', 'DmlTextHorizontalOverflowType')
    DmlTextStrike = _lazy_import(globals(), 'DmlTextStrike', 'aspose.words_foss.model.drawing.core.dml.text.dmltextstrike', 'DmlTextStrike')
    DmlTextVerticalOverflowType = _lazy_import(globals(), 'DmlTextVerticalOverflowType', 'aspose.words_foss.model.drawing.core.dml.text.dmltextverticaloverflowtype', 'DmlTextVerticalOverflowType')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')


def capitalization_to_dml(value: DmlCapitalization) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__capitalization_map.get_value(int(value), "")


def compression_state_to_dml(value: DmlCompressionState) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__compression_state_map.get_value(int(value), "")


def dml_to_capitalization(value: str) -> DmlCapitalization:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlCapitalization(dmlenum.__capitalization_map.get_value(value, int(DmlCapitalization.None_)))


def dml_to_compression_state(value: str) -> DmlCompressionState:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlCompressionState(dmlenum.__compression_state_map.get_value(value, int(DmlCompressionState.Email)))


def dml_to_effect_blend_mode(value: str) -> DmlEffectBlendMode:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlEffectBlendMode(dmlenum.__effect_blend_mode_map.get_value(value, int(DmlEffectBlendMode.Overlay)))


def dml_to_font_alignment(value: str) -> DmlFontAlignment:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlFontAlignment(dmlenum.__font_alignment_map.get_value(value, int(DmlFontAlignment.Baseline)))


def dml_to_font_collection_index(value: str) -> DmlFontCollectionIndex:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlFontCollectionIndex(dmlenum.__font_collection_index_map.get_value(value, int(DmlFontCollectionIndex.Major)))


def dml_to_path_fill_mode(value: str) -> DmlPathFillMode:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlPathFillMode(dmlenum.__path_fill_mode_map.get_value(value, int(DmlPathFillMode.Norm)))


def dml_to_pattern_type(value: str) -> PatternType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return PatternType(dmlenum.__pattern_type_map.get_value(value, 0))


def dml_to_preset_camera_type(value: str) -> DmlPresetCameraType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlPresetCameraType(dmlenum.__camera_type_map.get_value(value, int(DmlPresetCameraType.OrthographicFront)))


def dml_to_preset_shadow(value: str) -> DmlPresetShadow:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlPresetShadow(dmlenum.__preset_shadow_map.get_value(value, int(DmlPresetShadow.TopLeftDropShadow)))


def dml_to_rectangle_alignment(value: str) -> DmlRectangleAlignment:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlRectangleAlignment(dmlenum.__rectangle_alignment_map.get_value(value, int(DmlRectangleAlignment.TopLeft)))


def dml_to_shape_text_orientation(value: str) -> ShapeTextOrientation:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return ShapeTextOrientation(dmlenum.__text_orientation_map.get_value(value, int(ShapeTextOrientation.Horizontal)))


def dml_to_text_alignment(value: str) -> ParagraphAlignment:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return ParagraphAlignment(dmlenum.__text_alignment_map.get_value(value, int(ParagraphAlignment.Left)))


def dml_to_text_anchoring_type(value: str) -> DmlTextAnchoringType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlTextAnchoringType(dmlenum.__text_anchoring_type_map.get_value(value, int(DmlTextAnchoringType.Top)))


def dml_to_text_horizontal_overflow_type(value: str) -> DmlTextHorizontalOverflowType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlTextHorizontalOverflowType(dmlenum.__text_horizontal_overflow_type_map.get_value(value, int(DmlTextHorizontalOverflowType.Overflow)))


def dml_to_text_strike(value: str) -> DmlTextStrike:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlTextStrike(dmlenum.__text_strike_map.get_value(value, int(DmlTextStrike.No)))


def dml_to_text_underline_type(value: str) -> Underline:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return Underline(dmlenum.__text_underline_type_map.get_value(value, int(Underline.None_)))


def dml_to_text_vertical_overflow_type(value: str) -> DmlTextVerticalOverflowType:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return DmlTextVerticalOverflowType(dmlenum.__text_vertical_overflow_type_map.get_value(value, int(DmlTextVerticalOverflowType.Overflow)))


def dml_to_text_wrapping_type(value: str) -> TextBoxWrapMode:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return TextBoxWrapMode(dmlenum.__text_wrapping_type_map.get_value(value, int(TextBoxWrapMode.Square)))


def effect_blend_mode_to_dml(value: DmlEffectBlendMode) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__effect_blend_mode_map.get_value(int(value), "")


def fix_unsupported_value(value: ParagraphAlignment) -> ParagraphAlignment:
    # These items of ParagraphAlignment are not supported by DML, convert them to nearest by behaviour.
    if value in (ParagraphAlignment.ArabicMediumKashida, ParagraphAlignment.ArabicHighKashida):
        return ParagraphAlignment.Justify
    return value


def font_alignment_to_dml(value: DmlFontAlignment) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__font_alignment_map.get_value(int(value), "")


def font_collection_index_to_dml(value: DmlFontCollectionIndex) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__font_collection_index_map.get_value(int(value), "")


def is_not_supported_value(value: ParagraphAlignment) -> bool:
    return fix_unsupported_value(value) != value


def path_fill_mode_to_dml(value: DmlPathFillMode) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__path_fill_mode_map.get_value(int(value), "")


def pattern_type_to_dml(value: PatternType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__pattern_type_map.get_value(int(value), "")


def preset_camera_type_to_dml(value: DmlPresetCameraType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__camera_type_map.get_value(int(value), "")


def preset_shadow_to_dml(value: DmlPresetShadow) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__preset_shadow_map.get_value(int(value), "")


def rectangle_alignment_to_dml(value: DmlRectangleAlignment) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__rectangle_alignment_map.get_value(int(value), "")


def shape_text_orientation_to_dml(value: ShapeTextOrientation) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_orientation_map.get_value(int(value), "")


def text_alignment_to_dml(value: ParagraphAlignment) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_alignment_map.get_value(int(fix_unsupported_value(value)), "")


def text_anchoring_type_to_dml(value: DmlTextAnchoringType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_anchoring_type_map.get_value(int(value), "")


def text_horizontal_overflow_type_to_dml(value: DmlTextHorizontalOverflowType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_horizontal_overflow_type_map.get_value(int(value), "")


def text_strike_to_dml(value: DmlTextStrike) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_strike_map.get_value(int(value), "")


def text_underline_type_to_dml(value: Underline) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_underline_type_map.get_value(int(value), "")


def text_vertical_overflow_type_to_dml(value: DmlTextVerticalOverflowType) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_vertical_overflow_type_map.get_value(int(value), "")


def text_wrapping_type_to_dml(value: TextBoxWrapMode) -> str:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    return dmlenum.__text_wrapping_type_map.get_value(int(value), "")