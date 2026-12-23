from __future__ import annotations

import math
from typing import TYPE_CHECKING


from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.rw.dml.reader.dmlcolorreader import DmlColorReader
from aspose.words_foss.rw.dml.reader.dmlfillreader import DmlFillReader
from aspose.words_foss.model.drawing.core.dml.dmlpercentageutil import from_percent_or_dml_percent
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_effect_blend_mode
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_effect_dag_type
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_preset_shadow
    from aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment import DmlRectangleAlignment
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeblureffect import DmlShapeBlurEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapefilloverlayeffect import DmlShapeFillOverlayEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapegloweffect import DmlShapeGlowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeinnershadoweffect import DmlShapeInnerShadowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeoutershadoweffect import DmlShapeOuterShadowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapepresetshadoweffect import DmlShapePresetShadowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapereflectioneffect import DmlShapeReflectionEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapesoftedgeeffect import DmlShapeSoftEdgeEffect
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DmlColor = _lazy_import(globals(), 'DmlColor', 'aspose.words_foss.model.drawing.core.dml.colors.dmlcolor', 'DmlColor')
    dml_to_effect_blend_mode = _lazy_import(globals(), 'dml_to_effect_blend_mode', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_effect_blend_mode')
    dml_to_effect_dag_type = _lazy_import(globals(), 'dml_to_effect_dag_type', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_effect_dag_type')
    dml_to_preset_shadow = _lazy_import(globals(), 'dml_to_preset_shadow', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_preset_shadow')
    DmlRectangleAlignment = _lazy_import(globals(), 'DmlRectangleAlignment', 'aspose.words_foss.model.drawing.core.dml.fills.dmlrectanglealignment', 'DmlRectangleAlignment')
    DmlShapeBlurEffect = _lazy_import(globals(), 'DmlShapeBlurEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeblureffect', 'DmlShapeBlurEffect')
    DmlShapeEffectsCollection = _lazy_import(globals(), 'DmlShapeEffectsCollection', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection', 'DmlShapeEffectsCollection')
    DmlShapeFillOverlayEffect = _lazy_import(globals(), 'DmlShapeFillOverlayEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapefilloverlayeffect', 'DmlShapeFillOverlayEffect')
    DmlShapeGlowEffect = _lazy_import(globals(), 'DmlShapeGlowEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapegloweffect', 'DmlShapeGlowEffect')
    DmlShapeInnerShadowEffect = _lazy_import(globals(), 'DmlShapeInnerShadowEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeinnershadoweffect', 'DmlShapeInnerShadowEffect')
    DmlShapeOuterShadowEffect = _lazy_import(globals(), 'DmlShapeOuterShadowEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeoutershadoweffect', 'DmlShapeOuterShadowEffect')
    DmlShapePresetShadowEffect = _lazy_import(globals(), 'DmlShapePresetShadowEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapepresetshadoweffect', 'DmlShapePresetShadowEffect')
    DmlShapeReflectionEffect = _lazy_import(globals(), 'DmlShapeReflectionEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapereflectioneffect', 'DmlShapeReflectionEffect')
    DmlShapeSoftEdgeEffect = _lazy_import(globals(), 'DmlShapeSoftEdgeEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapesoftedgeeffect', 'DmlShapeSoftEdgeEffect')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo


class DmlShapeEffectReader(DmlReaderBase):
    __max_shadow_blur_value: float = 1270000.0
    __max_glow_blur_value: float = 1905000.0
    __max_shadow_distance_value: float = 2540000.0
    __max_reflection_distance_value: float = 1270000.0
    __max_scale_value: float = 2.0

    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__document_reader.compliance_info

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> DmlShapeEffect:
        shape_effect_reader = DmlShapeEffectReader(reader)

        name = reader.xml_reader.local_name
        if name == "blur":
            return shape_effect_reader.read_blur()
        if name == "fillOverlay":
            return shape_effect_reader.read_fill_overlay()
        if name == "glow":
            return shape_effect_reader.read_glow()
        if name == "innerShdw":
            return shape_effect_reader.read_inner_shadow()
        if name == "shadow" or name == "outerShdw":
            # "shadow" is the shadow definition for a text effect shadow.
            return shape_effect_reader.read_outer_shadow()
        if name == "prstShdw":
            return shape_effect_reader.read_preset_shadow()
        if name == "reflection":
            return shape_effect_reader.read_reflection()
        if name == "softEdge":
            return shape_effect_reader.read_soft_edge()
        DmlReaderBase.warn_unexpected_and_ignore_element(reader.xml_reader)
        return None

    def read_blur(self) -> DmlShapeBlurEffect:
        blur_effect = DmlShapeBlurEffect()
        # When blur is set in effectsLst radius is set in emus instead of pixels.
        rad = self.xml_reader.read_double_attribute("rad", 0.0)
        if rad != rad:
            emu = 0
        elif rad >= 2147483647.0:
            emu = 2147483647
        elif rad <= -2147483648.0:
            emu = -2147483648
        else:
            emu = math.trunc(rad)
        blur_effect.radius = convertutilcore.emu_to_pixel(emu)
        blur_effect.grow = self.xml_reader.read_bool_attribute("grow", True)
        return blur_effect

    @staticmethod
    def read_effects(reader: DocxDocumentReaderBase, isTheme: bool, isEffectDag: bool) -> DmlShapeEffectsCollection:
        effects = DmlShapeEffectsCollection(isTheme, isEffectDag)
        xml_reader = reader.xml_reader

        tag_name = xml_reader.local_name

        while xml_reader.move_to_next_attribute():
            attr_name = xml_reader.local_name
            if attr_name == "name":
                effects.dag_name = xml_reader.value
            elif attr_name == "type":
                effects.dag_type = dml_to_effect_dag_type(xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(xml_reader)

        while xml_reader.read_child(tag_name):
            # Children tags are effects tags.
            # Processing is delegated to the shape effect reader.
            dml_effect = DmlShapeEffectReader.read(reader)
            if dml_effect is not None:
                effects.add_effect(dml_effect)

        return effects

    def read_fill_overlay(self) -> DmlShapeFillOverlayEffect:
        fill_overlay_effect = DmlShapeFillOverlayEffect()
        fill_overlay_effect.blend = dml_to_effect_blend_mode(self.xml_reader.read_attribute("blend", ""))

        while self.xml_reader.read_child("fillOverlay"):
            name = self.xml_reader.local_name
            if name in ("blipFill", "gradFill", "grpFill", "pattFill", "noFill", "solidFill"):
                fill_overlay_effect.fill = DmlFillReader.read(self.__document_reader)
            else:
                DmlReaderBase.warn_unexpected_and_ignore_element(self.xml_reader)

        return fill_overlay_effect

    def read_glow(self) -> DmlShapeGlowEffect:
        glow_effect = DmlShapeGlowEffect()
        glow_effect.radius = DmlShapeEffectReader.validate(
            self.xml_reader.read_double_attribute("rad", 0.0),
            DmlShapeEffectReader.__max_glow_blur_value,
        )
        self.xml_reader.move_to_element()
        glow_effect.color = DmlColorReader.read_color(self.xml_reader, self.compliance_info)
        return glow_effect

    def read_inner_shadow(self) -> DmlShapeEffect:
        inner_shadow_effect = DmlShapeInnerShadowEffect()

        while self.xml_reader.move_to_next_attribute():
            name = self.xml_reader.local_name
            if name == "blurRad":
                inner_shadow_effect.blur_radius = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_shadow_blur_value,
                )
            elif name == "dist":
                inner_shadow_effect.distance = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_shadow_distance_value,
                )
            elif name == "dir":
                inner_shadow_effect.direction = DmlAngle(self.xml_reader.value_as_double)
            else:
                DmlReaderBase.warn_unexpected(self.xml_reader)

        self.xml_reader.move_to_element()
        inner_shadow_effect.color = DmlColorReader.read_color(self.xml_reader, self.compliance_info)

        return inner_shadow_effect

    def read_outer_shadow(self) -> DmlShapeOuterShadowEffect:
        outer_shadow_effect = DmlShapeOuterShadowEffect()

        while self.xml_reader.move_to_next_attribute():
            name = self.xml_reader.local_name
            if name == "blurRad":
                outer_shadow_effect.blur_radius = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_shadow_blur_value,
                )
            elif name == "dist":
                outer_shadow_effect.distance = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_shadow_distance_value,
                )
            elif name == "dir":
                outer_shadow_effect.direction = DmlAngle(self.xml_reader.value_as_double)
            elif name == "sx":
                outer_shadow_effect.horizontal_scale = DmlShapeEffectReader.validate_scale_value(
                    from_percent_or_dml_percent(self.xml_reader.value, self.compliance_info)
                )
            elif name == "sy":
                outer_shadow_effect.vertical_scale = DmlShapeEffectReader.validate_scale_value(
                    from_percent_or_dml_percent(self.xml_reader.value, self.compliance_info)
                )
            elif name == "kx":
                outer_shadow_effect.horizontal_skew = DmlAngle(self.xml_reader.value_as_double)
            elif name == "ky":
                outer_shadow_effect.vertical_skew = DmlAngle(self.xml_reader.value_as_double)
            elif name == "algn":
                outer_shadow_effect.alignment = DmlShapeEffectReader.value_to_alignment(self.xml_reader.value)
            elif name == "rotWithShape":
                outer_shadow_effect.rotate_with_shape = self.xml_reader.value_as_bool
            else:
                DmlReaderBase.warn_unexpected(self.xml_reader)

        self.xml_reader.move_to_element()

        # WORDSNET-20570 Added resilience to not allow 'null' color for non-empty shadow effect in model.
        color = DmlColorReader.read_color(self.xml_reader, self.compliance_info)
        outer_shadow_effect.color = DmlColor.empty() if color is None else color

        return outer_shadow_effect

    def read_preset_shadow(self) -> DmlShapePresetShadowEffect:
        prst_shadow_effect = DmlShapePresetShadowEffect()

        while self.xml_reader.move_to_next_attribute():
            name = self.xml_reader.local_name
            if name == "dist":
                prst_shadow_effect.distance = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_shadow_distance_value,
                )
            elif name == "dir":
                prst_shadow_effect.direction = DmlAngle(self.xml_reader.value_as_double)
            elif name == "prst":
                prst_shadow_effect.preset_shadow = dml_to_preset_shadow(self.xml_reader.value)
            else:
                DmlReaderBase.warn_unexpected(self.xml_reader)

        self.xml_reader.move_to_element()
        prst_shadow_effect.color = DmlColorReader.read_color(self.xml_reader, self.compliance_info)

        return prst_shadow_effect

    def read_reflection(self) -> DmlShapeEffect:
        reflection_effect = DmlShapeReflectionEffect()

        while self.xml_reader.move_to_next_attribute():
            name = self.xml_reader.local_name
            if name == "blurRad":
                reflection_effect.blur_radius = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_shadow_blur_value,
                )
            elif name == "stA":
                reflection_effect.start_alpha = from_percent_or_dml_percent(
                    self.xml_reader.value, self.compliance_info
                )
            elif name == "stPos":
                reflection_effect.start_position = from_percent_or_dml_percent(
                    self.xml_reader.value, self.compliance_info
                )
            elif name == "endA":
                reflection_effect.end_alpha = from_percent_or_dml_percent(
                    self.xml_reader.value, self.compliance_info
                )
            elif name == "endPos":
                reflection_effect.end_position = from_percent_or_dml_percent(
                    self.xml_reader.value, self.compliance_info
                )
            elif name == "dist":
                reflection_effect.distance = DmlShapeEffectReader.validate(
                    self.xml_reader.value_as_double,
                    DmlShapeEffectReader.__max_reflection_distance_value,
                )
            elif name == "dir":
                reflection_effect.direction = DmlAngle(self.xml_reader.value_as_double)
            elif name == "fadeDir":
                reflection_effect.fade_direction = DmlAngle(self.xml_reader.value_as_double)
            elif name == "sx":
                reflection_effect.horizontal_scale = DmlShapeEffectReader.validate_scale_value(
                    from_percent_or_dml_percent(self.xml_reader.value, self.compliance_info)
                )
            elif name == "sy":
                reflection_effect.vertical_scale = DmlShapeEffectReader.validate_scale_value(
                    from_percent_or_dml_percent(self.xml_reader.value, self.compliance_info)
                )
            elif name == "kx":
                reflection_effect.horizontal_skew = DmlAngle(self.xml_reader.value_as_double)
            elif name == "ky":
                reflection_effect.vertical_skew = DmlAngle(self.xml_reader.value_as_double)
            elif name == "algn":
                reflection_effect.alignment = DmlShapeEffectReader.value_to_alignment(self.xml_reader.value)
            elif name == "rotWithShape":
                reflection_effect.rotate_with_shape = self.xml_reader.value_as_bool
            else:
                DmlReaderBase.warn_unexpected(self.xml_reader)

        self.xml_reader.move_to_element()

        return reflection_effect

    def read_soft_edge(self) -> DmlShapeSoftEdgeEffect:
        soft_edge_effect = DmlShapeSoftEdgeEffect()
        soft_edge_effect.radius = self.xml_reader.read_double_attribute("rad", 0.0)
        return soft_edge_effect

    @staticmethod
    def validate(srcValue: float, maxValue: float) -> float:
        if srcValue < 0.0:
            srcValue = srcValue * (-1.0)

        if srcValue > maxValue:
            srcValue = maxValue

        return srcValue

    @staticmethod
    def validate_scale_value(srcValue: float) -> float:
        if srcValue > DmlShapeEffectReader.__max_scale_value:
            srcValue = 0.0

        return srcValue

    @staticmethod
    def value_to_alignment(value: str) -> DmlRectangleAlignment:
        if value == "tl":
            return DmlRectangleAlignment.TopLeft
        if value == "t":
            return DmlRectangleAlignment.Top
        if value == "tr":
            return DmlRectangleAlignment.TopRight
        if value == "l":
            return DmlRectangleAlignment.Left
        if value == "ctr":
            return DmlRectangleAlignment.Center
        if value == "r":
            return DmlRectangleAlignment.Right
        if value == "bl":
            return DmlRectangleAlignment.BottomLeft
        if value == "b":
            return DmlRectangleAlignment.Bottom
        if value == "br":
            return DmlRectangleAlignment.BottomRight
        if value == "none":  # appears in Dml Text Effects
            return DmlRectangleAlignment.None_
        return DmlRectangleAlignment.TopLeft

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader