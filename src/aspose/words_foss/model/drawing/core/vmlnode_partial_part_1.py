from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.adjustment import Adjustment
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from aspose.foundation.base import convertutilcore
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapesizevalidationhelper
    from aspose.words_foss.model.drawing import shapetypelibrary
    from aspose.words_foss.rw.vml import vmlutil
else:
    Adjustment = _lazy_import(globals(), 'Adjustment', 'aspose.words_foss.model.drawing.adjustment', 'Adjustment')
    AdjustmentCollection = _lazy_import(globals(), 'AdjustmentCollection', 'aspose.words_foss.model.drawing.adjustmentcollection', 'AdjustmentCollection')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapesizevalidationhelper = _lazy_import(globals(), 'shapesizevalidationhelper', 'aspose.words_foss.model.drawing', 'shapesizevalidationhelper')
    shapetypelibrary = _lazy_import(globals(), 'shapetypelibrary', 'aspose.words_foss.model.drawing', 'shapetypelibrary')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


class VmlNode_partial_part_1:
    @property
    def adjustments(self) -> AdjustmentCollection:
        if self._VmlNode__adjustments is None:
            self._VmlNode__adjustments = self.get_adjustment_collection()
        return self._VmlNode__adjustments

    @property
    def alternative_text(self) -> str:
        return self._shape.shape_pr.fetch_attr(shapeattr.ShapeDescription)

    @alternative_text.setter
    def alternative_text(self, value: str) -> None:
        self._shape.shape_pr.set_attr(shapeattr.ShapeDescription, value)

    @property
    def bi_level(self) -> bool:
        return self._shape.fetch_shape_attr_internal(shapeattr.ImageBiLevel)

    @bi_level.setter
    def bi_level(self, value: bool) -> None:
        self._shape.set_shape_attr_internal(shapeattr.ImageBiLevel, value)

    @property
    def brightness(self) -> float:
        from aspose.words_foss.model.drawing.imagedata import ImageData
        return ImageData.brightness_to_percent(
            convertutilcore.fixed_to_double(
                int(self._shape.fetch_shape_attr_internal(shapeattr.ImageBrightness))))

    @brightness.setter
    def brightness(self, value: float) -> None:
        from aspose.words_foss.model.drawing.imagedata import ImageData
        self._shape.set_shape_attr_internal(
            shapeattr.ImageBrightness,
            convertutilcore.double_to_fixed(ImageData.percent_to_brightness(value)))

    @property
    def contrast(self) -> float:
        from aspose.words_foss.model.drawing.imagedata import ImageData
        return ImageData.contrast_to_percent(
            convertutilcore.fixed_to_double(
                int(self._shape.fetch_shape_attr_internal(shapeattr.ImageContrast))))

    @contrast.setter
    def contrast(self, value: float) -> None:
        from aspose.words_foss.model.drawing.imagedata import ImageData
        self._shape.set_shape_attr_internal(
            shapeattr.ImageContrast,
            convertutilcore.double_to_fixed(ImageData.percent_to_contrast(value)))

    @property
    def coord_size_height(self) -> int:
        return int(self._shape.fetch_shape_attr_internal(shapeattr.CoordSizeHeight))

    @property
    def coord_size_width(self) -> int:
        return int(self._shape.fetch_shape_attr_internal(shapeattr.CoordSizeWidth))

    @property
    def crop_bottom(self) -> float:
        return convertutilcore.fixed_to_double(
            int(self._shape.fetch_shape_attr_internal(shapeattr.ImageCropBottom)))

    @crop_bottom.setter
    def crop_bottom(self, value: float) -> None:
        self.set_crop_coefficient(shapeattr.ImageCropBottom, value)

    @property
    def crop_left(self) -> float:
        return convertutilcore.fixed_to_double(
            int(self._shape.fetch_shape_attr_internal(shapeattr.ImageCropLeft)))

    @crop_left.setter
    def crop_left(self, value: float) -> None:
        self.set_crop_coefficient(shapeattr.ImageCropLeft, value)

    @property
    def crop_right(self) -> float:
        return convertutilcore.fixed_to_double(
            int(self._shape.fetch_shape_attr_internal(shapeattr.ImageCropRight)))

    @crop_right.setter
    def crop_right(self, value: float) -> None:
        self.set_crop_coefficient(shapeattr.ImageCropRight, value)

    @property
    def crop_top(self) -> float:
        return convertutilcore.fixed_to_double(
            int(self._shape.fetch_shape_attr_internal(shapeattr.ImageCropTop)))

    @crop_top.setter
    def crop_top(self, value: float) -> None:
        self.set_crop_coefficient(shapeattr.ImageCropTop, value)

    @property
    def decorative(self) -> bool:
        value = self._shape.shape_pr.fetch_attr(shapeattr.ShapeDescription)
        return value == '""'

    @decorative.setter
    def decorative(self, value: bool) -> None:
        if value:
            self._shape.shape_pr.set_attr(shapeattr.ShapeDescription, '""')
        elif self._shape.shape_pr.fetch_attr(shapeattr.ShapeDescription) == '""':
            self._shape.shape_pr.remove(shapeattr.ShapeDescription)

    @property
    def extrusion_enabled(self) -> bool:
        return self._shape.fetch_shape_attr_internal(shapeattr.TDOn)

    @property
    def fit_shape_to_text(self) -> bool:
        return self._shape.fetch_shape_attr_internal(shapeattr.TextboxFitShapeToText)

    @fit_shape_to_text.setter
    def fit_shape_to_text(self, value: bool) -> None:
        self._shape.set_shape_attr_internal(shapeattr.TextboxFitShapeToText, value)

    @property
    def flip_orientation(self) -> FlipOrientation:
        return FlipOrientation(self._shape.fetch_shape_attr_internal(shapeattr.Flip))

    @flip_orientation.setter
    def flip_orientation(self, value: FlipOrientation) -> None:
        self._shape.set_shape_attr_internal(shapeattr.Flip, value)

    def get_adjustment_collection(self) -> AdjustmentCollection:
        parent_pr = shapetypelibrary.get_shape_type_pr(self.shape_type)

        adjustments = AdjustmentCollection()
        for adjust_key in range(shapeattr.GeometryAdjust1, shapeattr.GeometryAdjust10 + 1):
            adjust_obj = self._shape.shape_pr[adjust_key]
            if adjust_obj is None and parent_pr is not None:
                adjust_obj = parent_pr[adjust_key]

            if adjust_obj is None:
                continue

            index = adjust_key - shapeattr.GeometryAdjust1 + 1
            adjust_value = int(adjust_obj)
            adjustments.add(Adjustment(index, adjust_value, self._shape))

        return adjustments

    @property
    def gray_scale(self) -> bool:
        return self._shape.fetch_shape_attr_internal(shapeattr.ImageGrayScale)

    @gray_scale.setter
    def gray_scale(self, value: bool) -> None:
        self._shape.set_shape_attr_internal(shapeattr.ImageGrayScale, value)

    @property
    def hidden(self) -> bool:
        return self._shape.shape_pr.fetch_attr(shapeattr.Hidden)

    @hidden.setter
    def hidden(self, value: bool) -> None:
        self._shape.shape_pr.set_attr(shapeattr.Hidden, value)

    @property
    def internal_margin_bottom(self) -> float:
        return convertutilcore.emu_to_point(
            int(self._shape.fetch_shape_attr_internal(shapeattr.TextboxBottom)))

    @internal_margin_bottom.setter
    def internal_margin_bottom(self, value: float) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.TextboxBottom, convertutilcore.point_to_emu(value))

    @property
    def internal_margin_left(self) -> float:
        return convertutilcore.emu_to_point(
            int(self._shape.fetch_shape_attr_internal(shapeattr.TextboxLeft)))

    @internal_margin_left.setter
    def internal_margin_left(self, value: float) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.TextboxLeft, convertutilcore.point_to_emu(value))

    @property
    def internal_margin_right(self) -> float:
        return convertutilcore.emu_to_point(
            int(self._shape.fetch_shape_attr_internal(shapeattr.TextboxRight)))

    @internal_margin_right.setter
    def internal_margin_right(self, value: float) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.TextboxRight, convertutilcore.point_to_emu(value))

    @property
    def internal_margin_top(self) -> float:
        return convertutilcore.emu_to_point(
            int(self._shape.fetch_shape_attr_internal(shapeattr.TextboxTop)))

    @internal_margin_top.setter
    def internal_margin_top(self, value: float) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.TextboxTop, convertutilcore.point_to_emu(value))

    @property
    def is_horizontal_rule(self) -> bool:
        return self._shape.fetch_shape_attr_internal(shapeattr.HROn)

    @property
    def is_word_art(self) -> bool:
        # WORDSNET-5500 It appears that not any shape can be treated as a WordArt object,
        # but only which have a special ShapeType, because of a WordArt requirements to the paths.
        return vmlutil.is_word_art(
            self.shape_type,
            self._shape.fetch_shape_attr_internal(shapeattr.GeoTextOn))

    @property
    def layout_flow(self) -> LayoutFlow:
        return LayoutFlow(self._shape.fetch_shape_attr_internal(shapeattr.TextboxLayoutFlow))

    @layout_flow.setter
    def layout_flow(self, value: LayoutFlow) -> None:
        self._shape.set_shape_attr_internal(shapeattr.TextboxLayoutFlow, value)

    @property
    def name(self) -> str:
        return self._shape.shape_pr.fetch_attr(shapeattr.ShapeName)

    @name.setter
    def name(self, value: str) -> None:
        self._shape.shape_pr.set_attr(shapeattr.ShapeName, value)

    @property
    def rotation(self) -> float:
        return convertutilcore.fixed_to_double(
            int(self._shape.fetch_shape_attr_internal(shapeattr.TransformRotation)))

    @rotation.setter
    def rotation(self, value: float) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.TransformRotation, convertutilcore.double_to_fixed(value))

    def set_coord_size_height_safe(self, height: int) -> None:
        self.set_coord_size_safe_core(shapeattr.CoordSizeHeight, height)

    def set_coord_size_safe_core(self, key: int, value: int) -> None:
        if value < 0:
            value = int(self._shape.fetch_inherited_shape_attr_internal(key))

        self._shape.set_shape_attr_internal(key, value)

    def set_coord_size_width_safe(self, width: int) -> None:
        self.set_coord_size_safe_core(shapeattr.CoordSizeWidth, width)

    def set_crop_coefficient(self, key: int, value: float) -> None:
        if value < -1.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")

        self._shape.set_shape_attr_internal(key, convertutilcore.double_to_fixed(value))

    def set_height_core(self, value: float, isThrow: bool) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.Height,
            shapesizevalidationhelper.validate_dimension(self._shape, value, isThrow, "height"))

    def set_width_core(self, value: float, isThrow: bool) -> None:
        self._shape.set_shape_attr_internal(
            shapeattr.Width,
            shapesizevalidationhelper.validate_dimension(self._shape, value, isThrow, "width"))

    @property
    def shape_type(self) -> ShapeType:
        # Use shape properties directly to avoid endless recursion.
        return ShapeType(self._shape.shape_pr.fetch_attr(shapeattr.ShapeType))

    @property
    def text_box_anchor(self) -> TextBoxAnchor:
        return TextBoxAnchor(self._shape.fetch_shape_attr_internal(shapeattr.TextboxAnchor))

    @text_box_anchor.setter
    def text_box_anchor(self, value: TextBoxAnchor) -> None:
        self._shape.set_shape_attr_internal(shapeattr.TextboxAnchor, value)

    @property
    def text_box_no_text_rotation(self) -> bool:
        return self._shape.fetch_shape_attr_internal(shapeattr.TextboxRotateText)

    @text_box_no_text_rotation.setter
    def text_box_no_text_rotation(self, value: bool) -> None:
        self._shape.set_shape_attr_internal(shapeattr.TextboxRotateText, value)

    @property
    def text_box_wrap_mode(self) -> TextBoxWrapMode:
        return TextBoxWrapMode(self._shape.fetch_shape_attr_internal(shapeattr.TextboxWrapMode))

    @text_box_wrap_mode.setter
    def text_box_wrap_mode(self, value: TextBoxWrapMode) -> None:
        self._shape.set_shape_attr_internal(shapeattr.TextboxWrapMode, value)

    @property
    def title(self) -> str:
        return self._shape.shape_pr.fetch_attr(shapeattr.ShapeTitle)

    @title.setter
    def title(self, value: str) -> None:
        self._shape.shape_pr.set_attr(shapeattr.ShapeTitle, value)