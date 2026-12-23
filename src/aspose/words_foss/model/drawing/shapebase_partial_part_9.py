from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapesoftedgeeffect import DmlShapeSoftEdgeEffect
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.fill import Fill
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.ifill import IFill
    from aspose.words_foss.model.drawing.reflectionformat import ReflectionFormat
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlFill = _lazy_import(globals(), 'DmlFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfill', 'DmlFill')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    DmlShapeEffect = _lazy_import(globals(), 'DmlShapeEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect', 'DmlShapeEffect')
    DmlShapeEffectsCollection = _lazy_import(globals(), 'DmlShapeEffectsCollection', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection', 'DmlShapeEffectsCollection')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Fill = _lazy_import(globals(), 'Fill', 'aspose.words_foss.model.drawing.fill', 'Fill')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    ReflectionFormat = _lazy_import(globals(), 'ReflectionFormat', 'aspose.words_foss.model.drawing.reflectionformat', 'ReflectionFormat')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection


class ShapeBase_partial_part_9:
    def can_be_filled(self, color: DrColor) -> bool:
        return ((color is not None)
                and self.fill_core.on
                and (self.fill_core.fill_type != FillTypeCore.Picture)
                and (self.fill_core.fill_type != FillTypeCore.Texture))

    @property
    def edge_radius(self) -> float:
        soft_edge = self.get_dml_shape_soft_edge_effect(False)
        if soft_edge is None:
            return 0.0
        return convertutilcore.emu_to_point(soft_edge.radius)

    @edge_radius.setter
    def edge_radius(self, value: float) -> None:
        soft_edge = self.get_dml_shape_soft_edge_effect(True)
        soft_edge.radius = convertutilcore.point_to_emu(value)

    @property
    def fill(self) -> Fill:
        if self._ShapeBase__fill is None:
            self._ShapeBase__fill = Fill(self)
        return self._ShapeBase__fill

    @property
    def fill_core(self) -> IFill:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            from aspose.words_foss.model.drawing.core.vmlfill import VmlFill
            if self._ShapeBase__fill_core is None:
                self._ShapeBase__fill_core = VmlFill()
        else:
            self._ShapeBase__fill_core = self.dml_node.fill
        self._ShapeBase__fill_core.parent = self
        return self._ShapeBase__fill_core

    def get_dml_shape_effect(self, type: DmlShapeEffectType, isCreate: bool) -> DmlShapeEffect:
        effects = self.get_dml_shape_effects_collection(isCreate)
        if effects is None:
            return None

        effect = effects[type]
        if effect is None and isCreate:
            effect = DmlShapeEffect.create_effect(type)
            effects.add_effect(effect)

        return effect

    def get_dml_shape_effects_collection(self, isCreate: bool) -> DmlShapeEffectsCollection:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        if self.dml_shape is None:
            raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)

        if self.dml_shape.effects is None and isCreate:
            self.dml_shape.effects = DmlShapeEffectsCollection()

        return self.dml_shape.effects

    def get_dml_shape_soft_edge_effect(self, isCreate: bool) -> DmlShapeSoftEdgeEffect:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        if self.dml_shape is None:
            raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)

        return self.get_dml_shape_effect(DmlShapeEffectType.SoftEdges, isCreate)

    @property
    def gradient_angle(self) -> float:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        if self.markup_language == ShapeMarkupLanguage.Vml:
            raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)

        return self.fill_core.angle

    @gradient_angle.setter
    def gradient_angle(self, value: float) -> None:
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        if self.markup_language == ShapeMarkupLanguage.Vml:
            raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)

        self.fill_core.angle = value

    @property
    def gradient_stops(self) -> 'GradientStopCollection':
        from aspose.words_foss.model.drawing.shapebase import ShapeBase
        if self.markup_language == ShapeMarkupLanguage.Dml:
            fill = self.fill_core
            if isinstance(fill, DmlGradientFill):
                return fill.gradient_stop_collection

        raise InvalidOperationException(ShapeBase._ShapeBase__invalid_action)

    @property
    def is_grid_calculation_supported(self) -> bool:
        if self.markup_language == ShapeMarkupLanguage.Vml:
            return True

        from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase
        dml_shape_base = self.dml_node
        return (isinstance(dml_shape_base, DmlShapeBase)
                and dml_shape_base.geometry.preset_name == "rect"
                and self.is_effect_extent_empty)

    @property
    def reflection(self) -> ReflectionFormat:
        if self._ShapeBase__reflection_format is None:
            self._ShapeBase__reflection_format = ReflectionFormat(self)
        return self._ShapeBase__reflection_format

    def set_fill(self, fill: IFill) -> None:
        if fill is None:
            self._ShapeBase__fill = None
            return

        from aspose.words_foss.model.drawing.core.vmlfill import VmlFill
        if ((isinstance(fill, VmlFill) and self.markup_language != ShapeMarkupLanguage.Vml)
                or (isinstance(fill, DmlFill) and self.markup_language != ShapeMarkupLanguage.Dml)):
            raise InvalidOperationException("Invalid fill type for this node.")

        if self.markup_language == ShapeMarkupLanguage.Vml:
            self._ShapeBase__fill_core = fill
        else:
            self.dml_node.fill = fill

        fill.parent = self

    def set_image(self, imageBytes: list[int]) -> None:
        if self.markup_language == ShapeMarkupLanguage.Dml:
            blip_fill = DmlBlipFill()
            self.set_fill(blip_fill)

        self.fill_core.set_image_bytes(imageBytes)

    def set_vml_gradient_fill(self, style: GradientStyle, variant: GradientVariant) -> None:
        from aspose.words_foss.model.drawing.core.vmlfill import VmlFill

        # Clear gradient colors that might be in the current fill.
        self.shape_pr.remove(shapeattr.FillShadeColors)
        # Clear filled flag.
        self.shape_pr.remove(shapeattr.Filled)

        # Path gradient
        if style == GradientStyle.FromCenter or style == GradientStyle.FromCorner:
            VmlFill.set_focus_positions(self.shape_pr, style, variant)
            self.shape_pr.set_attr_if_not_default(
                shapeattr.FillType,
                FillTypeCore.ShadeCenter if style == GradientStyle.FromCorner else FillTypeCore.ShadeShape)
        else:  # Linear gradient
            self.shape_pr.set_attr_if_not_default(
                shapeattr.FillAngle,
                convertutilcore.double_to_fixed(VmlFill.get_linear_gradient_angle(style)))
            self.shape_pr.set_attr_if_not_default(shapeattr.FillType, FillTypeCore.ShadeScale)

        # Need to remove the attribute because if the new value equals to default, it will be not set by
        # set_attr_if_not_default and the old value will be preserved.
        self.shape_pr.remove(shapeattr.FillFocus)
        self.shape_pr.set_attr_if_not_default(
            shapeattr.FillFocus, VmlFill.get_gradient_focus(style, variant))