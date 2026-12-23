from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
from aspose.words_foss.model.drawing.core.dml.common.dmlangle import DmlAngle
from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
    from aspose.words_foss.model.drawing.core.dml import dmlextensionuri
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.core.dml.idmlshapeprsource import IDmlShapePrSource
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.shapesizevalidationhelper import validate_dimension
    from aspose.words_foss.model.drawing.textpath import TextPath
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlExtensionListSource = _lazy_import(globals(), 'DmlExtensionListSource', 'aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource', 'DmlExtensionListSource')
    dmlextensionuri = _lazy_import(globals(), 'dmlextensionuri', 'aspose.words_foss.model.drawing.core.dml', 'dmlextensionuri')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    IDmlShapePrSource = _lazy_import(globals(), 'IDmlShapePrSource', 'aspose.words_foss.model.drawing.core.dml.idmlshapeprsource', 'IDmlShapePrSource')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    validate_dimension = _lazy_import(globals(), 'validate_dimension', 'aspose.words_foss.model.drawing.shapesizevalidationhelper', 'validate_dimension')
    TextPath = _lazy_import(globals(), 'TextPath', 'aspose.words_foss.model.drawing.textpath', 'TextPath')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode


class DmlNode_partial_part_3:
    @property
    def adjustments(self) -> AdjustmentCollection:
        if self._DmlNode__adjustments is None:
            self._DmlNode__adjustments = self.get_adjustment_collection()

        return self._DmlNode__adjustments

    @property
    def alternative_text(self) -> str:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is not None:
                return self.non_visual_pr.nv_drawing_properties.description

            return ""

        return self._shape.fetch_shape_attr_internal(shapeattr.ShapeDescription)

    @alternative_text.setter
    def alternative_text(self, value: str) -> None:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is None:
                self.non_visual_pr.nv_drawing_properties = DmlNvDrawingProperties()

            self.non_visual_pr.nv_drawing_properties.description = value

        self._shape.set_shape_attr_internal(shapeattr.ShapeDescription, value)

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        # This creates a node of the correct class and bitwise copies all fields.
        lhs = copy.copy(self)

        if self._DmlNode__non_visual_pr is not None:
            lhs._DmlNode__non_visual_pr = self._DmlNode__non_visual_pr.clone()

        if self._transform is not None:
            lhs._transform = self._transform.clone()

        lhs._DmlNode__extensions = DmlExtensionListSource.clone_extensions(self._DmlNode__extensions)

        # The mModelId field is skipped since it is immutable.

        return lhs

    @property
    def decorative(self) -> bool:
        if self.dml.fetch_shape_attr_internal(shapeattr.ShapeDescription) != "":
            return False

        doc_pr_extensions = self.doc_pr_extensions
        if doc_pr_extensions is None:
            return False

        ext = doc_pr_extensions[dmlextensionuri.Decorative]
        return ext is not None and ext.decorative

    @decorative.setter
    def decorative(self, value: bool) -> None:
        if self.doc_pr_extensions is None:
            self.doc_pr_extensions = StringToObjDictionary[DmlExtension]()

        ext = DmlExtension.get_or_create_extension(self.doc_pr_extensions, dmlextensionuri.Decorative)
        ext.decorative = value

    @property
    def extensions(self) -> StringToObjDictionary[DmlExtension]:
        return self._DmlNode__extensions

    @extensions.setter
    def extensions(self, value: StringToObjDictionary[DmlExtension]) -> None:
        self._DmlNode__extensions = value

    @property
    def extrusion_enabled(self) -> bool:
        if isinstance(self, IDmlShapePrSource):
            source = self
            shape_3_d_properties = source.shape_3_d_properties
            scene_3_d_properties = source.scene_3_d_properties

            return (shape_3_d_properties is not None) or (scene_3_d_properties is not None)

        return False

    @property
    def flip_orientation(self) -> FlipOrientation:
        return self.transform.flip_orientation

    @flip_orientation.setter
    def flip_orientation(self, value: FlipOrientation) -> None:
        self.transform.flip_orientation = value

    @property
    def hidden(self) -> bool:
        # WORDSNET-16976 Take "Hidden" value from non-visual properties for nested shapes.
        if (not self._shape.is_top_level) and (self.non_visual_pr is not None) \
                and (self.non_visual_pr.nv_drawing_properties is not None):
            return self.non_visual_pr.nv_drawing_properties.hidden

        return self._shape.fetch_shape_attr_internal(shapeattr.Hidden)

    @hidden.setter
    def hidden(self, value: bool) -> None:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is None:
                self.non_visual_pr.nv_drawing_properties = DmlNvDrawingProperties()

            self.non_visual_pr.nv_drawing_properties.hidden = value

        # This attributes has to be set for nested and top level shapes, due to currently DML->VML
        # conversion does not take in attention the "Hidden" property of the non-visual properties,
        # it just copy attributes. Probably, after fixing this conversion, it will be possible to avoid
        # set of the attribute below.
        self._shape.set_shape_attr_internal(shapeattr.Hidden, value)

    @property
    def is_horizontal_rule(self) -> bool:
        return False

    @property
    def is_update_dimensions_from_relative(self) -> bool:
        return True

    @property
    def is_word_art(self) -> bool:
        return False

    @property
    def name(self) -> str:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is not None:
                return self.non_visual_pr.nv_drawing_properties.name

            return ""

        return self._shape.fetch_shape_attr_internal(shapeattr.ShapeName)

    @name.setter
    def name(self, value: str) -> None:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is None:
                self.non_visual_pr.nv_drawing_properties = DmlNvDrawingProperties()

            self.non_visual_pr.nv_drawing_properties.name = value

        self._shape.set_shape_attr_internal(shapeattr.ShapeName, value)

    @property
    def ole_format(self) -> OleFormat:
        return None

    @property
    def rotation(self) -> float:
        return self.transform.rotation.value_in_degrees

    @rotation.setter
    def rotation(self, value: float) -> None:
        # Previous rotation angle should be taken into account.
        self.update_effect_extent(value)

        self.transform.rotation = DmlAngle.from_degrees(value)

    def set_height_core(self, value: float, isThrow: bool) -> None:
        valid_height = validate_dimension(self._shape, value, isThrow, "height")
        self._shape.set_shape_attr_internal(shapeattr.Height, valid_height)
        self._shape.set_shape_attr_internal(
            shapeattr.GraphicFrameExtHeight, float(convertutilcore.point_to_emu(valid_height)))

        # WORDSNET-16239 Convert to EMUs only if shape is not in group.
        if self.dml.is_top_level:
            valid_height = convertutilcore.point_to_emu(valid_height)

        self.transform.height = mathutil.double_to_int(valid_height)

    def set_width_core(self, value: float, isThrow: bool) -> None:
        valid_width = validate_dimension(self._shape, value, isThrow, "width")
        self._shape.set_shape_attr_internal(shapeattr.Width, valid_width)
        self._shape.set_shape_attr_internal(
            shapeattr.GraphicFrameExtWidth, float(convertutilcore.point_to_emu(valid_width)))

        # WORDSNET-16239 Convert to EMUs only if shape is not in group.
        if self.dml.is_top_level:
            valid_width = convertutilcore.point_to_emu(valid_width)

        self.transform.width = mathutil.double_to_int(valid_width)

    @property
    def text_path(self) -> TextPath:
        # Dml shape cannot be WordArt, but to avoid exception we return
        # the new TextPath (the same we do for example for all other VML shapes).
        return TextPath(self._shape)

    @property
    def title(self) -> str:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is not None:
                return self.non_visual_pr.nv_drawing_properties.title

            return ""

        return self._shape.fetch_shape_attr_internal(shapeattr.ShapeTitle)

    @title.setter
    def title(self, value: str) -> None:
        if not self._shape.is_top_level:
            if self.non_visual_pr.nv_drawing_properties is None:
                self.non_visual_pr.nv_drawing_properties = DmlNvDrawingProperties()

            self.non_visual_pr.nv_drawing_properties.title = value

        self._shape.set_shape_attr_internal(shapeattr.ShapeTitle, value)