from __future__ import annotations

import math
import struct
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlutilcore
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.drawing import geometryutil
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock import DmlLock
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    dmlutilcore = _lazy_import(globals(), 'dmlutilcore', 'aspose.words_foss.model.drawing.core.dml', 'dmlutilcore')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    geometryutil = _lazy_import(globals(), 'geometryutil', 'aspose.foundation.drawing', 'geometryutil')
    DmlLock = _lazy_import(globals(), 'DmlLock', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock', 'DmlLock')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
    from aspose.words_foss.model.drawing.core.horizontalrule import HorizontalRule


def _cs_int(value: float) -> int:
    # C# (int) of a double or float: truncates toward zero, saturates, NaN gives 0.
    if value != value:
        return 0
    if value >= 2147483647.0:
        return 2147483647
    if value <= -2147483648.0:
        return -2147483648
    return int(value)


def _to_single(value: float) -> float:
    # C# (float) of a double: rounds to the nearest 32-bit float.
    try:
        return struct.unpack("<f", struct.pack("<f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


class DmlNode_partial_part_1:
    @property
    def aspect_ratio_locked(self) -> bool:
        if self._shape.is_top_level:
            # For top level shapes we have to use LockAspectRatio read from cNvGraphicFramePr->graphicFrameLocks
            # and stored inside ShapePr.
            if self._shape.shape_pr.contains(shapeattr.LockAspectRatio):
                return bool(self._shape.shape_pr.get_direct_attr(shapeattr.LockAspectRatio))
        else:
            # For child shapes we have to use LockAspectRatio read from cNvSpPr->spLocks
            # and stored inside CNvProperties.Locks.
            dml_lock = self._shape.dml_node.non_visual_pr.c_nv_properties.locks.get_lock(DmlLock.NoChangeAspect)
            if dml_lock is not None:
                return bool(dml_lock)
        return False

    @aspect_ratio_locked.setter
    def aspect_ratio_locked(self, value: bool) -> None:
        if self._shape.is_top_level:
            self._shape.shape_pr.set_attr(shapeattr.LockAspectRatio, value)
        self._shape.dml_node.non_visual_pr.c_nv_properties.locks.add_lock(DmlLock.NoChangeAspect, value)

    @property
    def coord_origin_x(self) -> int:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        if isinstance(self.transform, DmlGroupTransform):
            return _cs_int(self.transform.child_x)
        return _cs_int(self.transform.x)

    @coord_origin_x.setter
    def coord_origin_x(self, value: int) -> None:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        if isinstance(self.transform, DmlGroupTransform):
            self.transform.child_x = float(value)
        else:
            self.transform.x = float(value)

    @property
    def coord_origin_y(self) -> int:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        if isinstance(self.transform, DmlGroupTransform):
            return _cs_int(self.transform.child_y)
        return _cs_int(self.transform.y)

    @coord_origin_y.setter
    def coord_origin_y(self, value: int) -> None:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        if isinstance(self.transform, DmlGroupTransform):
            self.transform.child_y = float(value)
        else:
            self.transform.y = float(value)

    @property
    def coord_size_height(self) -> int:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        group_transform = self.transform
        if isinstance(group_transform, DmlGroupTransform):
            if self.dml_node_type == DmlNodeType.WordprocessingCanvas:
                return convertutilcore.point_to_emu(self._shape.height)
            if not mathutil.is_zero(group_transform.child_height):
                return _cs_int(group_transform.child_height)
            return _cs_int(group_transform.height)
        return self.height

    @property
    def coord_size_width(self) -> int:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        group_transform = self.transform
        if isinstance(group_transform, DmlGroupTransform):
            # WORDSNET-12565 WordprocessingCanvas does not have CoordSize,
            # CoordSize is the same as original shape size.
            if self.dml_node_type == DmlNodeType.WordprocessingCanvas:
                return convertutilcore.point_to_emu(self._shape.width)
            if not mathutil.is_zero(group_transform.child_width):
                return _cs_int(group_transform.child_width)
            return _cs_int(group_transform.width)
        return self.width

    @property
    def dml_node_type(self) -> DmlNodeType:
        raise NotImplementedError

    @property
    def fit_shape_to_text(self) -> bool:
        from aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode import DmlShapeAutoFitMode
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            dml_shape_auto_fit_mode = self.text_body_pr.auto_fit_mode
            if isinstance(dml_shape_auto_fit_mode, DmlShapeAutoFitMode):
                return True
        return False

    @fit_shape_to_text.setter
    def fit_shape_to_text(self, value: bool) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
        from aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode import DmlShapeAutoFitMode
        from aspose.words_foss.model.drawing.core.dml.text.dmlnoautofitmode import DmlNoAutoFitMode
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            dml_shape = self
            if dml_shape.text_shape is None:
                dml_shape.text_shape = DmlTextShape()
            text_body_pr = dml_shape.text_body_pr
            if value:
                text_body_pr.auto_fit_mode = DmlShapeAutoFitMode()
            else:
                text_body_pr.auto_fit_mode = DmlNoAutoFitMode()

    def get_internal_margin(self, key: int) -> float:
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            body_pr = self.text_body_pr
            if key == shapeattr.TextboxLeft:
                return convertutilcore.emu_to_point(body_pr.left_inset)
            if key == shapeattr.TextboxTop:
                return convertutilcore.emu_to_point(body_pr.top_inset)
            if key == shapeattr.TextboxRight:
                return convertutilcore.emu_to_point(body_pr.right_inset)
            if key == shapeattr.TextboxBottom:
                return convertutilcore.emu_to_point(body_pr.bottom_inset)
        return 0.0

    @property
    def height(self) -> int:
        dml_transform = self.transform
        return _cs_int(dml_transform.height)

    @property
    def horizontal_rule(self) -> HorizontalRule:
        return None

    def initialize_transform(self) -> None:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmltransform import DmlTransform
        self._transform = DmlTransform()

    @property
    def internal_margin_bottom(self) -> float:
        return self.get_internal_margin(shapeattr.TextboxBottom)

    @internal_margin_bottom.setter
    def internal_margin_bottom(self, value: float) -> None:
        self.set_internal_margin(shapeattr.TextboxBottom, value)

    @property
    def internal_margin_left(self) -> float:
        return self.get_internal_margin(shapeattr.TextboxLeft)

    @internal_margin_left.setter
    def internal_margin_left(self, value: float) -> None:
        self.set_internal_margin(shapeattr.TextboxLeft, value)

    @property
    def internal_margin_right(self) -> float:
        return self.get_internal_margin(shapeattr.TextboxRight)

    @internal_margin_right.setter
    def internal_margin_right(self, value: float) -> None:
        self.set_internal_margin(shapeattr.TextboxRight, value)

    @property
    def internal_margin_top(self) -> float:
        return self.get_internal_margin(shapeattr.TextboxTop)

    @internal_margin_top.setter
    def internal_margin_top(self, value: float) -> None:
        self.set_internal_margin(shapeattr.TextboxTop, value)

    @property
    def layout_flow(self) -> LayoutFlow:
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            return dmlutilcore.dml_to_text_vertical_type(
                self.text_body_pr.text_orientation,
                self.normal_east_asian_flow)
        return LayoutFlow.Horizontal

    @layout_flow.setter
    def layout_flow(self, value: LayoutFlow) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            dml_shape = self
            if dml_shape.text_shape is None:
                dml_shape.text_shape = DmlTextShape()
            dml_shape.text_body_pr.text_orientation = dmlutilcore.text_vertical_type_to_dml(value)

    def set_coord_size_height_safe(self, height: int) -> None:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        group_transform = self.transform
        if isinstance(group_transform, DmlGroupTransform):
            group_transform.child_height = float(height)

    def set_coord_size_width_safe(self, width: int) -> None:
        from aspose.words_foss.model.drawing.core.dml.transforms.dmlgrouptransform import DmlGroupTransform
        group_transform = self.transform
        if isinstance(group_transform, DmlGroupTransform):
            group_transform.child_width = float(width)

    def set_dml_transform(self, transform: DmlTransform) -> None:
        # If DrawingML is not top level we must set its dimensions from transform.
        # This is required to be able render nested dmls.
        if self._shape is not None and not self._shape.is_top_level:
            shape_pr = self._shape.shape_pr
            shape_pr.set_attr(shapeattr.Left, transform.x)
            shape_pr.set_attr(shapeattr.Top, transform.y)
            shape_pr.set_attr(shapeattr.Width, transform.width)
            shape_pr.set_attr(shapeattr.Height, transform.height)

    def set_internal_margin(self, key: int, value: float) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            int_value = convertutilcore.point_to_emu(value)
            dml_shape = self
            if dml_shape.text_shape is None:
                dml_shape.text_shape = DmlTextShape()
            if key == shapeattr.TextboxLeft:
                dml_shape.text_body_pr.left_inset = int_value
            elif key == shapeattr.TextboxTop:
                dml_shape.text_body_pr.top_inset = int_value
            elif key == shapeattr.TextboxRight:
                dml_shape.text_body_pr.right_inset = int_value
            elif key == shapeattr.TextboxBottom:
                dml_shape.text_body_pr.bottom_inset = int_value

    @property
    def text_box_anchor(self) -> TextBoxAnchor:
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            return dmlutilcore.dml_to_textbox_anchor(self.text_body_pr.anchor)
        return TextBoxAnchor.Top

    @text_box_anchor.setter
    def text_box_anchor(self, value: TextBoxAnchor) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            dml_shape = self
            if dml_shape.text_shape is None:
                dml_shape.text_shape = DmlTextShape()
            dml_shape.text_body_pr.anchor = dmlutilcore.textbox_anchor_to_dml(value)

    @property
    def text_box_no_text_rotation(self) -> bool:
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            return self.text_body_pr.is_text_upright
        return False

    @text_box_no_text_rotation.setter
    def text_box_no_text_rotation(self, value: bool) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            dml_shape = self
            if dml_shape.text_shape is None:
                dml_shape.text_shape = DmlTextShape()
            dml_shape.text_body_pr.is_text_upright = value

    @property
    def text_box_wrap_mode(self) -> TextBoxWrapMode:
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            return self.text_body_pr.text_wrapping_type
        return TextBoxWrapMode.None_

    @text_box_wrap_mode.setter
    def text_box_wrap_mode(self, value: TextBoxWrapMode) -> None:
        from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
        if self.dml_node_type in (DmlNodeType.WordprocessingShape, DmlNodeType.Shape):
            dml_shape = self
            if dml_shape.text_shape is None:
                dml_shape.text_shape = DmlTextShape()
            dml_shape.text_body_pr.text_wrapping_type = value

    @property
    def transform(self) -> DmlTransform:
        if self._transform is None:
            self.initialize_transform()
        return self._transform

    @transform.setter
    def transform(self, value: DmlTransform) -> None:
        self._transform = value
        self.set_dml_transform(self._transform)

    def update_effect_extent(self, value: float) -> None:
        # The code below is not really calculating EffectExtent.
        # It's just a stub to avoid issues for some rotation changing, but a lot of cases are broken.
        norm_angle = mathutil.normalize_angle(value)
        size_box = self._shape.gets_size_box_for_bounds(norm_angle)

        # Bounds should be rotated by an angle equal to the difference between
        # the previous shape's rotation angle and new value.
        rotate = _to_single(_to_single(norm_angle) - _to_single(self._shape.rotation))
        rotated_bounds = geometryutil.get_rotated_rectangle_bounds(self._shape.bounds_with_effects, rotate)

        left = convertutilcore.point_to_emu(max(_cs_int(_to_single(size_box.left - rotated_bounds.left)), 0))
        top = convertutilcore.point_to_emu(max(_cs_int(_to_single(size_box.top - rotated_bounds.top)), 0))
        right = convertutilcore.point_to_emu(max(_cs_int(_to_single(rotated_bounds.right - size_box.right)), 0))
        bottom = convertutilcore.point_to_emu(max(_cs_int(_to_single(rotated_bounds.bottom - size_box.bottom)), 0))

        self._shape.set_shape_attr_internal(shapeattr.DmlEffectExtentLeft, left)
        self._shape.set_shape_attr_internal(shapeattr.DmlEffectExtentTop, top)
        self._shape.set_shape_attr_internal(shapeattr.DmlEffectExtentRight, right)
        self._shape.set_shape_attr_internal(shapeattr.DmlEffectExtentBottom, bottom)

    @property
    def width(self) -> int:
        dml_transform = self.transform
        return _cs_int(dml_transform.width)