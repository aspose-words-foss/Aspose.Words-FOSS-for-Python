from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.bwmode import BWMode
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.model.drawing.core.dml.shapeeffects.dmlshapeeffectscollection import DmlShapeEffectsCollection
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.geometries.dmlgeometry import DmlGeometry
    from aspose.words_foss.model.drawing.core.dml.outlines.dmloutline import DmlOutline
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle


class IDmlShapePrSource(ABC):
    @property
    @abstractmethod
    def bw_mode(self) -> BWMode:
        raise NotImplementedError

    @bw_mode.setter
    @abstractmethod
    def bw_mode(self, value: BWMode) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def effects(self) -> DmlShapeEffectsCollection:
        raise NotImplementedError

    @effects.setter
    @abstractmethod
    def effects(self, value: DmlShapeEffectsCollection) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def fill(self) -> "DmlFill":
        raise NotImplementedError

    @fill.setter
    @abstractmethod
    def fill(self, value: "DmlFill") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def geometry(self) -> "DmlGeometry":
        raise NotImplementedError

    @geometry.setter
    @abstractmethod
    def geometry(self, value: "DmlGeometry") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def outline(self) -> "DmlOutline":
        raise NotImplementedError

    @outline.setter
    @abstractmethod
    def outline(self, value: "DmlOutline") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def scene_3_d_properties(self) -> DmlScene3DProperties:
        raise NotImplementedError

    @scene_3_d_properties.setter
    @abstractmethod
    def scene_3_d_properties(self, value: DmlScene3DProperties) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def shape_3_d_properties(self) -> DmlShape3DProperties:
        raise NotImplementedError

    @shape_3_d_properties.setter
    @abstractmethod
    def shape_3_d_properties(self, value: DmlShape3DProperties) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def sp_pr_extensions(self) -> "StringToObjDictionary[DmlExtension]":
        raise NotImplementedError

    @sp_pr_extensions.setter
    @abstractmethod
    def sp_pr_extensions(self, value: "StringToObjDictionary[DmlExtension]") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def style(self) -> "DmlShapeStyle":
        raise NotImplementedError

    @style.setter
    @abstractmethod
    def style(self, value: "DmlShapeStyle") -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def transform(self) -> DmlTransform:
        raise NotImplementedError

    @transform.setter
    @abstractmethod
    def transform(self, value: DmlTransform) -> None:
        raise NotImplementedError