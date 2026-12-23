from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlfillablenode import DmlFillableNode
from aspose.words_foss.model.drawing.core.dml.idmlcommonshapeprsource import IDmlCommonShapePrSource
from aspose.words_foss.model.drawing.core.dml.idmlshapeprsource import IDmlShapePrSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.dml.dmleffectsstyleresolver import DmlEffectsStyleResolver
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
else:
    BWMode = _lazy_import(globals(), 'BWMode', 'aspose.words_foss.model.drawing.core.bwmode', 'BWMode')
    DmlEffectsStyleResolver = _lazy_import(globals(), 'DmlEffectsStyleResolver', 'aspose.words_foss.model.drawing.core.dml.dmleffectsstyleresolver', 'DmlEffectsStyleResolver')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    DmlGeometry = _lazy_import(globals(), 'DmlGeometry', 'aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry', 'DmlGeometry')


class DmlShapeBase(DmlFillableNode, IDmlShapePrSource, IDmlCommonShapePrSource):

    def __init__(self) -> None:
        super().__init__()
        self.__sp_pr_extensions = None
        self.__geometry = None
        self.__outline = None
        self.__style = None
        self.__dml_bw_mode = BWMode(255)
        self.__scene_3_d_properties = None
        self.__shape_3_d_properties = None
        self.__effects_style_resolver = None

    @property
    def bw_mode(self) -> BWMode:
        return self.__dml_bw_mode

    @bw_mode.setter
    def bw_mode(self, value: BWMode) -> None:
        self.__dml_bw_mode = value

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        lhs = super().clone(isCloneChildren, cloningListener)

        if self._transform is not None:
            lhs._transform = self._transform.clone()

        if self.__geometry is not None:
            lhs.geometry = self.__geometry.clone()

        if self.__outline is not None:
            lhs.outline = self.__outline.clone()

        if self.__style is not None:
            lhs.style = self.__style.clone()

        if self.__scene_3_d_properties is not None:
            lhs.__scene_3_d_properties = self.__scene_3_d_properties.clone()

        if self.__shape_3_d_properties is not None:
            lhs.__shape_3_d_properties = self.__shape_3_d_properties.clone()

        lhs.__effects_style_resolver = None

        if self.__sp_pr_extensions is not None:
            lhs.__sp_pr_extensions = DmlExtensionListSource.clone_extensions(self.__sp_pr_extensions)

        return lhs

    @property
    def effects(self) -> DmlShapeEffectsCollection:
        if self._effects is None and self.effects_style_resolver.effects is not None:
            self._effects = self.effects_style_resolver.effects
        return self._effects

    @effects.setter
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        self._effects = value

    @property
    def effects_style_resolver(self) -> DmlEffectsStyleResolver:
        if self.__effects_style_resolver is None:
            self.__effects_style_resolver = DmlEffectsStyleResolver(self.style, self.dml.document_theme)
        return self.__effects_style_resolver

    @property
    def geometry(self) -> DmlGeometry:
        if self.__geometry is None:
            self.__geometry = DmlGeometry()
        return self.__geometry

    @geometry.setter
    def geometry(self, value: DmlGeometry) -> None:
        self.__geometry = value

    @property
    def outline(self) -> 'DmlOutline':
        from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
        # If outline isn't specified then we will use the outline provided by the shape's style.
        if self.__outline is None:
            self.__outline = DmlOutline()
        return self.__outline

    @outline.setter
    def outline(self, value: 'DmlOutline') -> None:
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

    def should_build_using_squeezed_size(self) -> bool:
        return False

    @property
    def sp_pr_extensions(self) -> 'StringToObjDictionary[DmlExtension]':
        return self.__sp_pr_extensions

    @sp_pr_extensions.setter
    def sp_pr_extensions(self, value: 'StringToObjDictionary[DmlExtension]') -> None:
        self.__sp_pr_extensions = value

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value