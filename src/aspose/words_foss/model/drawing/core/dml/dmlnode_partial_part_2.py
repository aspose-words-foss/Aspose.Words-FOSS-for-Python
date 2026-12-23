from __future__ import annotations
import math
from typing import cast

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.adjustment import Adjustment
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from aspose.foundation.base import argumentutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.effects.dmlbileveleffect import DmlBiLevelEffect
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprshape import DmlCnvPrShape
    from aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype import DmlEffectType
    from aspose.words_foss.model.drawing.core.dml.effects.dmlgrayscaleeffect import DmlGrayScaleEffect
    from aspose.words_foss.model.drawing.core.dml.effects.dmlluminanceeffect import DmlLuminanceEffect
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.guides.dmloneargumentformula import DmlOneArgumentFormula
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    Adjustment = _lazy_import(globals(), 'Adjustment', 'aspose.words_foss.model.drawing.adjustment', 'Adjustment')
    AdjustmentCollection = _lazy_import(globals(), 'AdjustmentCollection', 'aspose.words_foss.model.drawing.adjustmentcollection', 'AdjustmentCollection')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlBiLevelEffect = _lazy_import(globals(), 'DmlBiLevelEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlbileveleffect', 'DmlBiLevelEffect')
    DmlCnvPrShape = _lazy_import(globals(), 'DmlCnvPrShape', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprshape', 'DmlCnvPrShape')
    DmlEffectType = _lazy_import(globals(), 'DmlEffectType', 'aspose.words_foss.model.drawing.core.dml.effects.dmleffecttype', 'DmlEffectType')
    DmlGrayScaleEffect = _lazy_import(globals(), 'DmlGrayScaleEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlgrayscaleeffect', 'DmlGrayScaleEffect')
    DmlLuminanceEffect = _lazy_import(globals(), 'DmlLuminanceEffect', 'aspose.words_foss.model.drawing.core.dml.effects.dmlluminanceeffect', 'DmlLuminanceEffect')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlOneArgumentFormula = _lazy_import(globals(), 'DmlOneArgumentFormula', 'aspose.words_foss.model.drawing.core.dml.guides.dmloneargumentformula', 'DmlOneArgumentFormula')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


class DmlNode_partial_part_2:
    @property
    def bi_level(self) -> bool:
        return self.get_dml_image_effect_value(DmlEffectType.BiLevel)

    @bi_level.setter
    def bi_level(self, value: bool) -> None:
        self.set_dml_image_effects(DmlEffectType.BiLevel, value)

    @property
    def brightness(self) -> float:
        return self.get_dml_luminance_effect_value(shapeattr.ImageBrightness)

    @brightness.setter
    def brightness(self, value: float) -> None:
        self.set_dml_luminance_effect(shapeattr.ImageBrightness, value)

    @property
    def contrast(self) -> float:
        return self.get_dml_luminance_effect_value(shapeattr.ImageContrast)

    @contrast.setter
    def contrast(self, value: float) -> None:
        self.set_dml_luminance_effect(shapeattr.ImageContrast, value)

    @property
    def crop_bottom(self) -> float:
        return self.get_crop(shapeattr.ImageCropBottom)

    @crop_bottom.setter
    def crop_bottom(self, value: float) -> None:
        self.set_crop_attr(shapeattr.ImageCropBottom, value)

    @property
    def crop_left(self) -> float:
        return self.get_crop(shapeattr.ImageCropLeft)

    @crop_left.setter
    def crop_left(self, value: float) -> None:
        self.set_crop_attr(shapeattr.ImageCropLeft, value)

    @property
    def crop_right(self) -> float:
        return self.get_crop(shapeattr.ImageCropRight)

    @crop_right.setter
    def crop_right(self, value: float) -> None:
        self.set_crop_attr(shapeattr.ImageCropRight, value)

    @property
    def crop_top(self) -> float:
        return self.get_crop(shapeattr.ImageCropTop)

    @crop_top.setter
    def crop_top(self, value: float) -> None:
        self.set_crop_attr(shapeattr.ImageCropTop, value)

    def get_adjustment_collection(self) -> AdjustmentCollection:
        adjustments = AdjustmentCollection()

        dml_guides = self.dml.dml_shape.geometry.guides
        for guide in dml_guides.adjustable_values:
            formula = guide.formula if isinstance(guide.formula, DmlOneArgumentFormula) else None
            argumentutil.check_not_null(formula, "formula")

            name = guide.name
            value = formatterpal.try_parse_int(formula.x)

            # If there are no custom values available, we will use preset values to work
            # with in order to prevent any updates to the collection during the work.
            # However, if custom values are available, we will use those instead.
            if not dml_guides.has_custom_adjustable_values():
                adjustments.add(Adjustment(name, value, formula, self._shape))
            else:
                if not guide.is_preset:
                    adjustments.add(Adjustment(name, value, formula, self._shape))

        return adjustments

    def get_crop(self, key: int) -> float:
        if self.dml_node_type == DmlNodeType.Picture:
            from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
            dml_blip_fill = cast(DmlPicture, self).blip_fill
            s_rec = dml_blip_fill.source_rectangle

            if key == shapeattr.ImageCropTop:
                return self.validate_value(s_rec.top_offset)
            if key == shapeattr.ImageCropBottom:
                return self.validate_value(s_rec.bottom_offset)
            if key == shapeattr.ImageCropLeft:
                return self.validate_value(s_rec.left_offset)
            if key == shapeattr.ImageCropRight:
                return self.validate_value(s_rec.right_offset)
            return 0.0

        return 0.0

    def get_dml_image_effect_value(self, type: DmlEffectType) -> bool:
        if self.dml_node_type == DmlNodeType.Picture:
            from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
            dml_blip = cast(DmlPicture, self).blip_fill.blip

            if len(dml_blip.effects) > 0:
                for effect in dml_blip.effects:
                    if effect.type_ == type:
                        return True

        return False

    def get_dml_luminance_effect_value(self, key: int) -> float:
        if self.dml_node_type == DmlNodeType.Picture:
            from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
            dml_blip = cast(DmlPicture, self).blip_fill.blip

            if len(dml_blip.effects) > 0:
                for effect in dml_blip.effects:
                    if effect.type_ == DmlEffectType.Luminance:
                        if key == shapeattr.ImageBrightness:
                            return effect.brightness
                        if key == shapeattr.ImageContrast:
                            return effect.contrast

        # The default value is 0.5.
        return 0.5

    def get_offset_rectangle(self) -> DmlPercentageOffsetRectangle:
        if self.dml_node_type != DmlNodeType.Picture:
            return None

        from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
        fill = cast(DmlPicture, self).blip_fill
        return fill.source_rectangle

    @property
    def gray_scale(self) -> bool:
        return self.get_dml_image_effect_value(DmlEffectType.GrayScale)

    @gray_scale.setter
    def gray_scale(self, value: bool) -> None:
        self.set_dml_image_effects(DmlEffectType.GrayScale, value)

    def set_crop_attr(self, key: int, value: float) -> None:
        sr_offset_rectangle = self.get_offset_rectangle()
        if sr_offset_rectangle is None:
            return

        if key == shapeattr.ImageCropTop:
            sr_offset_rectangle.top_offset = self.validate_value(value)
        elif key == shapeattr.ImageCropBottom:
            sr_offset_rectangle.bottom_offset = self.validate_value(value)
        elif key == shapeattr.ImageCropLeft:
            sr_offset_rectangle.left_offset = self.validate_value(value)
        elif key == shapeattr.ImageCropRight:
            sr_offset_rectangle.right_offset = self.validate_value(value)

    def set_dml_image_effects(self, type: DmlEffectType, value: object) -> None:
        # andrnosk: WORDSNET-12025 Apply or remove DmlGrayScaleEffect.
        if self.dml_node_type == DmlNodeType.Picture:
            from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
            fill = cast(DmlPicture, self).blip_fill
            if fill is not None:
                dml_blip_effects = fill.blip.effects

                if value:
                    dml_effect = None

                    if type == DmlEffectType.GrayScale:
                        dml_effect = DmlGrayScaleEffect()
                    elif type == DmlEffectType.BiLevel:
                        dml_effect = DmlBiLevelEffect()

                        # In MS Word you can set 25, 50, 75 percent, so i think 50 looks good as default value.
                        dml_effect.threshold = 0.5

                    if dml_effect is not None:
                        dml_blip_effects.append(dml_effect)
                else:
                    # If false, remove this effect.
                    for i in range(len(dml_blip_effects)):
                        dml_effect = dml_blip_effects[i]
                        if dml_effect.type_ == type:
                            del dml_blip_effects[i]
                            break

    def set_dml_luminance_effect(self, key: int, value: float) -> None:
        if self.dml_node_type == DmlNodeType.Picture:
            from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
            fill = cast(DmlPicture, self).blip_fill
            if fill is not None:
                blip = fill.blip
                effect = None

                # Check if this effect is already applied. If yes, then just set new brightness/contrast.
                for dml_effect in blip.effects:
                    if dml_effect.type_ == DmlEffectType.Luminance:
                        effect = dml_effect
                        break

                if effect is None:
                    # Create new DmlLuminanceEffect add to effects collection, and then set new brightness/contrast.
                    effect = DmlLuminanceEffect()
                    blip.effects.append(effect)

                # Set brightness/contrast.
                if key == shapeattr.ImageBrightness:
                    effect.brightness = value
                elif key == shapeattr.ImageContrast:
                    effect.contrast = value

    @property
    def shape_type(self) -> ShapeType:
        shape_type = ShapeType.NonPrimitive

        if (self.dml_node_type == DmlNodeType.GroupShape
                or self.dml_node_type == DmlNodeType.WordprocessingGroupShape
                or self.dml_node_type == DmlNodeType.WordprocessingCanvas
                or self.dml_node_type == DmlNodeType.SpTree
                or self.dml_node_type == DmlNodeType.LockedCanvas
                or self.dml_node_type == DmlNodeType.GraphicFrame):
            return ShapeType.Group

        if self.dml_node_type == DmlNodeType.Picture:
            return ShapeType.Image

        if (self.dml_node_type == DmlNodeType.Shape
                or self.dml_node_type == DmlNodeType.WordprocessingShape
                or self.dml_node_type == DmlNodeType.ConnectorShape):
            from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
            shape_type = dmlenum.dml_preset_geom_to_shape_type(
                cast(DmlShape, self).geometry.preset_name)

            if self._shape.has_textbox and shape_type == ShapeType.Rectangle:
                nv_pr = None
                if (self._DmlNode__non_visual_pr is not None
                        and self._DmlNode__non_visual_pr.c_nv_properties is not None):
                    nv_pr = self.non_visual_pr.c_nv_properties

                # WORDSNET-17530 Take in account "txBox" attribute of the "cNvSpPr",
                # while determining DML textbox.
                if isinstance(nv_pr, DmlCnvPrShape) and nv_pr.text_box:
                    shape_type = ShapeType.TextBox

        return shape_type

    @staticmethod
    def validate_value(value: float) -> float:
        # Fix of issue WORDSNET-13552 uses crop instead of clipping canvas,
        # and rounding to 2 digits produces incorrect output. So increases number of digits after dot to 5 for proper output.
        # Equivalent to System.Math.Round(value, 5, MidpointRounding.AwayFromZero).
        if abs(value) < 1e16:
            power10 = 100000.0
            value *= power10
            fraction, value = math.modf(value)
            if abs(fraction) >= 0.5:
                value += math.copysign(1.0, fraction)
            value /= power10
        return value