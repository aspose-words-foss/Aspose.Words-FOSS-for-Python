from __future__ import annotations
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from aspose.words_foss.model.drawing.core.graphic import Graphic
from aspose.words_foss.model.drawing.core.dml.idmlextensionlistsource import IDmlExtensionListSource
from aspose.words_foss.model.drawing.core.dml.dmlnode_partial_part_1 import DmlNode_partial_part_1
from aspose.words_foss.model.drawing.core.dml.dmlnode_partial_part_2 import DmlNode_partial_part_2
from aspose.words_foss.model.drawing.core.dml.dmlnode_partial_part_3 import DmlNode_partial_part_3
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprbase import DmlNvPrBase
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect import DmlShapeEffect
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype import DmlShapeEffectType
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlShapeEffect = _lazy_import(globals(), 'DmlShapeEffect', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffect', 'DmlShapeEffect')
    DmlShapeEffectsCollection = _lazy_import(globals(), 'DmlShapeEffectsCollection', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection', 'DmlShapeEffectsCollection')
    DmlShapeEffectType = _lazy_import(globals(), 'DmlShapeEffectType', 'aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffecttype', 'DmlShapeEffectType')
    ShadowType = _lazy_import(globals(), 'ShadowType', 'aspose.words_foss.model.drawing.shadowtype', 'ShadowType')


class DmlNode(DmlNode_partial_part_1, DmlNode_partial_part_2, DmlNode_partial_part_3, Graphic, IDmlExtensionListSource):
    def __init__(self) -> None:
        super().__init__()
        self.__model_id: DmlModelId = None
        self.__non_visual_pr: DmlNvPrBase = None
        self.__normal_east_asian_flow: bool = False
        self._transform: DmlTransform = None
        self.__extensions: StringToObjDictionary[DmlExtension] = None
        self.__doc_pr_extensions: StringToObjDictionary[DmlExtension] = None
        self.__adjustments: AdjustmentCollection = None

    @property
    def dml(self) -> ShapeBase:
        return self._shape

    @property
    def doc_pr_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__doc_pr_extensions

    @doc_pr_extensions.setter
    def doc_pr_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__doc_pr_extensions = value

    def get_shadow_shape_effect(self, isAllowAutoCreate: bool) -> DmlShapeEffect:
        from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase

        dml_shape_base = self if isinstance(self, DmlShapeBase) else None
        if isAllowAutoCreate:
            argumentutil.check_not_null(dml_shape_base, "Shadow.ShapeEffect")
            argumentutil.check_not_null(dml_shape_base.effects, "Shadow.ShapeEffect")

        if dml_shape_base is not None and dml_shape_base.effects is not None:
            for effect in dml_shape_base.effects:
                if effect.is_shadow_effect:
                    return effect

        if isAllowAutoCreate:
            self.try_set_shadow_type(DmlShapeEffectType.PresetShadow, ShadowType.Shadow1)
            return self.get_shadow_shape_effect(False)

        return None

    @property
    def model_id(self) -> DmlModelId:
        return self.__model_id

    @model_id.setter
    def model_id(self, value: DmlModelId) -> None:
        self.__model_id = value

    @property
    def non_visual_pr(self) -> DmlNvPrBase:
        return self.__non_visual_pr

    @non_visual_pr.setter
    def non_visual_pr(self, value: DmlNvPrBase) -> None:
        self.__non_visual_pr = value

    @property
    def normal_east_asian_flow(self) -> bool:
        return self.__normal_east_asian_flow

    @normal_east_asian_flow.setter
    def normal_east_asian_flow(self, value: bool) -> None:
        self.__normal_east_asian_flow = value

    @property
    def parent(self) -> Node:
        return self._shape.parent_node

    def remove_shadow(self) -> None:
        from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase

        dml_shape_base = self if isinstance(self, DmlShapeBase) else None
        if dml_shape_base is not None and dml_shape_base.effects is not None:
            dml_shape_base.effects.remove_effect(DmlShapeEffectType.PresetShadow)
            dml_shape_base.effects.remove_effect(DmlShapeEffectType.InnerShadow)
            dml_shape_base.effects.remove_effect(DmlShapeEffectType.OuterShadow)

            if dml_shape_base.effects.count == 0:
                dml_shape_base.effects = None

    def set_drawing_ml(self, dml: ShapeBase) -> None:
        self._shape = dml

    @property
    def shadow_color(self) -> Color:
        shadow_shape_effect = self.get_shadow_shape_effect(False)
        if shadow_shape_effect is None or shadow_shape_effect.color is None:
            return Color.from_argb(255, 0, 0, 0)

        return shadow_shape_effect.color.create_dr_color(self._shape.document_theme, None).to_native_color()

    @shadow_color.setter
    def shadow_color(self, value: Color) -> None:
        shadow_shape_effect = self.get_shadow_shape_effect(True)
        shadow_shape_effect.color = DmlHexRgbColor.from_dr_color(DrColor.from_native_color(value))
        if value.is_empty:
            shadow_shape_effect.color.update_alpha(0.0)

    @property
    def shadow_enabled(self) -> bool:
        from aspose.words_foss.model.drawing.core.dml.dmlfillablenode import DmlFillableNode

        fillable_node = self if isinstance(self, DmlFillableNode) else None
        if fillable_node is not None and fillable_node.effects is not None:
            for dml_shape_effect in fillable_node.effects:
                if (dml_shape_effect.effect_type == DmlShapeEffectType.InnerShadow or
                        dml_shape_effect.effect_type == DmlShapeEffectType.OuterShadow or
                        dml_shape_effect.effect_type == DmlShapeEffectType.PresetShadow):
                    return True

        return False

    @property
    def shadow_transparency(self) -> float:
        shadow_shape_effect = self.get_shadow_shape_effect(False)
        if shadow_shape_effect is None or shadow_shape_effect.color is None:
            return 0.0

        return 1.0 - shadow_shape_effect.color.alpha.value

    @shadow_transparency.setter
    def shadow_transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Shadow.Transparency")

        shadow_shape_effect = self.get_shadow_shape_effect(True)
        shadow_shape_effect.color.update_alpha(1.0 - value)

    @property
    def shadow_type(self) -> ShadowType:
        from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase

        dml_shape_base = self if isinstance(self, DmlShapeBase) else None
        effects = dml_shape_base.effects if dml_shape_base is not None else None
        if effects is None:
            return ShadowType.ShadowMixed

        for effect in effects:
            if effect.is_shadow_effect:
                return effect.shadow_type

        return ShadowType.ShadowMixed

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        if self.try_set_shadow_type(DmlShapeEffectType.PresetShadow, value):
            return

        if self.try_set_shadow_type(DmlShapeEffectType.InnerShadow, value):
            return

        self.try_set_shadow_type(DmlShapeEffectType.OuterShadow, value)

    def try_set_shadow_type(self, effectType: DmlShapeEffectType, shadowType: ShadowType) -> bool:
        from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase

        dml_shape_base = self if isinstance(self, DmlShapeBase) else None
        if dml_shape_base is None:
            return False

        has_effects = dml_shape_base.effects is not None

        effect = None
        if has_effects:
            effect = dml_shape_base.effects[effectType]

        has_effect = effect is not None
        if not has_effect:
            effect = DmlShapeEffect.create_effect(effectType)

        if not effect.try_set_shadow_type(shadowType):
            return False

        if not has_effects:
            dml_shape_base.effects = DmlShapeEffectsCollection()

        if not has_effect:
            dml_shape_base.effects.add_effect(effect)

        return True