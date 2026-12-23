from __future__ import annotations

import copy

from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from aspose.words_foss.model.drawing.core.dml.idmlshapeprsource import IDmlShapePrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr import DmlChartSpPr
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
else:
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DmlChartSpPr = _lazy_import(globals(), 'DmlChartSpPr', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartsppr', 'DmlChartSpPr')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')


class DefaultShapeProperties(IDmlShapePrSource, IDmlCommonShapePrSource):
    def __init__(self) -> None:
        super().__init__()
        self.__sp_pr_extensions = None
        self.__transform = None
        # Set special value to avoid BWMode writing.
        self.__bw_mode = BWMode(255)
        self.__geometry = None
        self.__fill = None
        self.__outline = None
        self.__style = None
        self.__effects = None
        self.__scene_3_d_properties = None
        self.__shape_3_d_properties = None

    @property
    def bw_mode(self) -> BWMode:
        return self.__bw_mode

    @bw_mode.setter
    def bw_mode(self, value: BWMode) -> None:
        self.__bw_mode = value

    def clone(self) -> DefaultShapeProperties:
        lhs = copy.copy(self)

        if self.__transform is not None:
            lhs.__transform = self.__transform.clone()
        if self.__geometry is not None:
            lhs.__geometry = self.__geometry.clone()
        if self.__fill is not None:
            lhs.__fill = self.__fill.clone()
        if self.__outline is not None:
            lhs.__outline = self.__outline.clone()
        if self.__style is not None:
            lhs.__style = self.__style.clone()
        if self.__effects is not None:
            lhs.__effects = self.__effects.clone()
        if self.__scene_3_d_properties is not None:
            lhs.__scene_3_d_properties = self.__scene_3_d_properties.clone()
        if self.__shape_3_d_properties is not None:
            lhs.__shape_3_d_properties = self.__shape_3_d_properties.clone()
        if self.__sp_pr_extensions is not None:
            lhs.__sp_pr_extensions = DmlExtensionListSource.clone_extensions(
                self.__sp_pr_extensions
            )

        return lhs

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        return self.__effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self.__effects = value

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

    def get_dml_chart_sp_pr(self) -> DmlChartSpPr:
        sp_pr = DmlChartSpPr()
        sp_pr.outline = self.outline
        sp_pr.fill = self.fill
        return sp_pr

    @property
    def outline(self) -> DmlOutline:
        return self.__outline

    @outline.setter
    def outline(self, value: DmlOutline) -> None:
        self.__outline = value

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

    @property
    def sp_pr_extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self.__sp_pr_extensions

    @sp_pr_extensions.setter
    def sp_pr_extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self.__sp_pr_extensions = value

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