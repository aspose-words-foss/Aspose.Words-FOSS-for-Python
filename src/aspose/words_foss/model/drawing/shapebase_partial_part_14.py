from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from dotnet.drawing import Color
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapegloweffect import DmlShapeGlowEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapereflectioneffect import DmlShapeReflectionEffect
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class ShapeBase_partial_part_14:
    @property
    def blur(self) -> float:
        reflection = self.get_dml_shape_reflection_effect(False)
        if reflection is None:
            return 0.0
        return convertutilcore.emu_to_point(reflection.blur_radius)

    @blur.setter
    def blur(self, value: float) -> None:
        argumentutil.check_non_negative(value, "Reflection.Blur")
        reflection = self.get_dml_shape_reflection_effect(True)
        reflection.blur_radius = convertutilcore.point_to_emu(value)

    @property
    def color(self) -> Color:
        glow = self.get_dml_shape_glow_effect(False)
        if glow is None:
            return DrColor.Black.to_native_color()
        return glow.color.create_dr_color(self.document_theme, None).to_native_color()

    @color.setter
    def color(self, value: Color) -> None:
        glow = self.get_dml_shape_glow_effect(True)
        glow.color = DmlHexRgbColor.from_dr_color(DrColor.from_native_color(value))

    @property
    def distance(self) -> float:
        reflection = self.get_dml_shape_reflection_effect(False)
        if reflection is None:
            return 0.0
        return convertutilcore.emu_to_point(reflection.distance)

    @distance.setter
    def distance(self, value: float) -> None:
        argumentutil.check_non_negative(value, "Reflection.Distance")
        reflection = self.get_dml_shape_reflection_effect(True)
        reflection.distance = convertutilcore.point_to_emu(value)

    @property
    def fillable_theme_provider(self) -> IThemeProvider:
        return self.document_theme

    def get_dml_shape_glow_effect(self, isCreate: bool) -> DmlShapeGlowEffect:
        if self.dml_shape is None:
            from aspose.words_foss.model.drawing.shapebase import ShapeBase
            raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)
        return self.get_dml_shape_effect(DmlShapeEffectType.Glow, isCreate)

    def get_dml_shape_reflection_effect(self, isCreate: bool) -> DmlShapeReflectionEffect:
        if self.dml_shape is None:
            from aspose.words_foss.model.drawing.shapebase import ShapeBase
            raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)
        return self.get_dml_shape_effect(DmlShapeEffectType.Reflection, isCreate)

    def get_transparency(self, color: DmlColor) -> float:
        if color.alpha is None:
            return 0.0
        return 1 - color.alpha.value

    @property
    def radius(self) -> float:
        glow = self.get_dml_shape_glow_effect(False)
        if glow is None:
            return 0.0
        return convertutilcore.emu_to_point(glow.radius)

    @radius.setter
    def radius(self, value: float) -> None:
        glow = self.get_dml_shape_glow_effect(True)
        glow.radius = convertutilcore.point_to_emu(value)

    @property
    def reflection_size(self) -> float:
        reflection = self.get_dml_shape_reflection_effect(False)
        if reflection is None:
            return 0.0
        return reflection.end_position

    @reflection_size.setter
    def reflection_size(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Reflection.Size")
        reflection = self.get_dml_shape_reflection_effect(True)
        reflection.end_position = value

    @property
    def reflection_transparency(self) -> float:
        reflection = self.get_dml_shape_reflection_effect(False)
        if reflection is None:
            return 0.0
        return 1.0 - reflection.start_alpha

    @reflection_transparency.setter
    def reflection_transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Reflection.Transparency")
        reflection = self.get_dml_shape_reflection_effect(True)
        reflection.start_alpha = 1.0 - value

    def remove_glow(self) -> None:
        if self.dml_shape is None or self.dml_shape.effects is None:
            return
        self.dml_shape.effects.remove_effect(DmlShapeEffectType.Glow)

    def remove_reflection(self) -> None:
        if self.dml_shape is None or self.dml_shape.effects is None:
            return
        self.dml_shape.effects.remove_effect(DmlShapeEffectType.Reflection)

    def remove_soft_edge(self) -> None:
        if self.dml_shape is None or self.dml_shape.effects is None:
            return
        self.dml_shape.effects.remove_effect(DmlShapeEffectType.SoftEdges)

    def set_transparency(self, color: DmlColor, value: float) -> None:
        color.update_alpha(1 - value)

    @property
    def transparency(self) -> float:
        glow = self.get_dml_shape_glow_effect(False)
        if glow is None or glow.color is None:
            return 0.0
        alpha = glow.color.alpha
        if alpha is None:
            return 0.0
        return 1.0 - alpha.value

    @transparency.setter
    def transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Glow.Transparency")
        glow = self.get_dml_shape_glow_effect(True)
        if glow.color is None:
            glow.color = DmlHexRgbColor()
        glow.color.update_alpha(1.0 - value)