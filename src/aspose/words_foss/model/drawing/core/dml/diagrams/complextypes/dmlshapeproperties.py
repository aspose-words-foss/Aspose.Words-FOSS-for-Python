from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from aspose.words_foss.model.drawing.core.dml.idmlshapeprsource import IDmlShapePrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.dmleffectsstyleresolver import DmlEffectsStyleResolver
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
    from aspose.words_foss.model.document.documentbase import DocumentBase
else:
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DmlEffectsStyleResolver = _lazy_import(globals(), 'DmlEffectsStyleResolver', 'aspose.words_foss.model.drawing.core.dml.dmleffectsstyleresolver', 'DmlEffectsStyleResolver')


class DmlShapeProperties(IDmlShapePrSource, IDmlCommonShapePrSource):
    def __init__(self, doc: DocumentBase) -> None:
        self.__bw_mode: BWMode = BWMode(255)  # Set special value to avoid BWMode writing.
        self.__transform = None
        self.__geometry = None
        self.__fill = None
        self.__outline = None
        self.__style = None
        self.__effects = None
        self.__scene_3_d_properties = None
        self.__shape_3_d_properties = None
        self.__doc = doc
        self.__effects_style_resolver = None
        self.__ext_lst = None

    @property
    def bw_mode(self) -> BWMode:
        return self.__bw_mode

    @bw_mode.setter
    def bw_mode(self, value: BWMode) -> None:
        self.__bw_mode = value

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        if self.__effects is None and self.effects_style_resolver.effects is not None:
            self.__effects = self.effects_style_resolver.effects
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

    @property
    def effects_style_resolver(self) -> DmlEffectsStyleResolver:
        if self.__effects_style_resolver is None:
            self.__effects_style_resolver = DmlEffectsStyleResolver(
                self.style, self.__doc.get_theme_internal())
        return self.__effects_style_resolver

    @property
    def fill(self) -> DmlFill:
        return self.__fill

    @fill.setter
    def fill(self, value: DmlFill) -> None:
        self.__fill = value

    @property
    def geometry(self) -> DmlGeometry:
        return self.__geometry

    @geometry.setter
    def geometry(self, value: DmlGeometry) -> None:
        self.__geometry = value

    @property
    def outline(self) -> DmlOutline:
        return self.__outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.__outline = value

    @property
    def scene_3_d_properties(self) -> DmlScene3DProperties:
        if self.__scene_3_d_properties is not None:
            return self.__scene_3_d_properties
        return self.effects_style_resolver.scene_3_d_properties

    @scene_3_d_properties.setter
    def scene_3_d_properties(self, value: DmlScene3DProperties) -> None:
        self.__scene_3_d_properties = value

    @property
    def shape_3_d_properties(self) -> DmlShape3DProperties:
        if self.__shape_3_d_properties is not None:
            return self.__shape_3_d_properties
        return self.effects_style_resolver.shape_3_d_properties

    @shape_3_d_properties.setter
    def shape_3_d_properties(self, value: DmlShape3DProperties) -> None:
        self.__shape_3_d_properties = value

    @property
    def sp_pr_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__ext_lst

    @sp_pr_extensions.setter
    def sp_pr_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__ext_lst = value

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value

    @property
    def transform(self) -> DmlTransform:
        return self.__transform

    @transform.setter
    def transform(self, value: DmlTransform) -> None:
        self.__transform = value