from __future__ import annotations

from aspose.words_foss.model.themes.effectstyle import EffectStyle
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties


class DmlEffectsStyleResolver:
    def __init__(self, style: DmlShapeStyle, theme: IThemeProvider) -> None:
        self.__effect_style: EffectStyle | None = None
        self.__style: DmlShapeStyle = style
        self.__theme: IThemeProvider = theme

    @property
    def effect_style(self) -> EffectStyle:
        if self.__effect_style is None and self.__style is not None:
            self.__effect_style = self.__style.get_effect_style(self.__theme)
        return self.__effect_style

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        style = self.effect_style
        return None if style is None else style.effects

    @property
    def scene_3_d_properties(self) -> DmlScene3DProperties:
        style = self.effect_style
        return None if style is None else style.scene_3_d_properties

    @property
    def shape_3_d_properties(self) -> DmlShape3DProperties:
        style = self.effect_style
        return None if style is None else style.shape_3_d_properties