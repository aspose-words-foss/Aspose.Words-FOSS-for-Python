from __future__ import annotations

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection


class EffectStyle:
    def __init__(self) -> None:
        self.__scene_3_d_properties: DmlScene3DProperties | None = None
        self.__shape_3_d_properties: DmlShape3DProperties | None = None
        self.__effects: DmlShapeEffectsCollection | None = None

    def clone(self) -> EffectStyle:
        new_effect_style = EffectStyle()

        if self.__scene_3_d_properties is not None:
            new_effect_style.__scene_3_d_properties = self.__scene_3_d_properties.clone()

        if self.__shape_3_d_properties is not None:
            new_effect_style.__shape_3_d_properties = self.__shape_3_d_properties.clone()

        if self.__effects is not None:
            new_effect_style.__effects = self.__effects.clone()

        return new_effect_style

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

    @property
    def scene_3_d_properties(self) -> DmlScene3DProperties:
        return self.__scene_3_d_properties

    @scene_3_d_properties.setter
    def scene_3_d_properties(self, value: DmlScene3DProperties) -> None:
        self.__scene_3_d_properties = value

    @property
    def shape_3_d_properties(self) -> DmlShape3DProperties:
        return self.__shape_3_d_properties

    @shape_3_d_properties.setter
    def shape_3_d_properties(self, value: DmlShape3DProperties) -> None:
        self.__shape_3_d_properties = value