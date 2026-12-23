from __future__ import annotations

import math
from typing import TYPE_CHECKING, overload

from aspose.foundation.images.pal.cantcreatebitmapexception import CantCreateBitmapException
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.shape import Shape
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.images import imageutil
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult import FieldUpdateActionApplyResult
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing import FieldUpdateActionDoNothing
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.text.heightrule import HeightRule
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.fields.fieldresult.noderangefieldresult import NodeRangeFieldResult
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldUpdateActionApplyResult = _lazy_import(globals(), 'FieldUpdateActionApplyResult', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactionapplyresult', 'FieldUpdateActionApplyResult')
    FieldUpdateActionDoNothing = _lazy_import(globals(), 'FieldUpdateActionDoNothing', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactiondonothing', 'FieldUpdateActionDoNothing')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')
    HeightRule = _lazy_import(globals(), 'HeightRule', 'aspose.words_foss.model.text.heightrule', 'HeightRule')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeRangeFieldResult = _lazy_import(globals(), 'NodeRangeFieldResult', 'aspose.words_foss.model.fields.fieldresult.noderangefieldresult', 'NodeRangeFieldResult')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.fields.linksandreferences.ifieldincludepicturecode import IFieldIncludePictureCode
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat


def _float_div(a: float, b: float) -> float:
    # C# double division never raises: it gives an infinity or NaN.
    try:
        return a / b
    except ZeroDivisionError:
        if a != a or a == 0.0:
            return math.nan
        negative = (math.copysign(1.0, a) < 0) != (math.copysign(1.0, b) < 0)
        return -math.inf if negative else math.inf


def _float_min(a: float, b: float) -> float:
    # System.Math.Min returns NaN when either argument is NaN.
    if a != a or b != b:
        return math.nan
    return a if a < b else b


class FieldIncludePictureUpdater:
    __invalid_file_name_error_message: str = "Error! Filename not specified."

    class FieldIncludePictureUpdaterSize:
        def __init__(self, width: float, height: float) -> None:
            self.__width = width
            self.__height = height

        @property
        def height(self) -> float:
            return self.__height

        def scale(self, scale: float) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
            return FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize(
                self.__width * scale, self.__height * scale)

        @property
        def width(self) -> float:
            return self.__width

    def __init__(self, field: Field, fieldCode: IFieldIncludePictureCode) -> None:
        self.__field = field
        self.__field_code = fieldCode

    def adjust_image_size(self, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        imageSize = self.adjust_image_size_to_shape(imageSize)
        imageSize = self.adjust_image_size_to_frame(imageSize)
        imageSize = self.adjust_image_size_to_table_cell(imageSize)
        imageSize = self.adjust_image_size_to_page(imageSize)

        return imageSize

    def adjust_image_size_to_frame(self, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        paragraph = self.__field.start.parent_paragraph
        para_pr = paragraph.para_pr

        if not para_pr.has_frame_attributes:
            return imageSize

        if para_pr.has_frame_width:
            return FieldIncludePictureUpdater.adjust_image_size_to_frame_width(
                paragraph.paragraph_format, imageSize)
        return FieldIncludePictureUpdater.adjust_image_size_to_frame_height(
            paragraph.paragraph_format, imageSize)

    @staticmethod
    def adjust_image_size_to_frame_height(format: ParagraphFormat, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        # MS Word behaviour is more difficult. Picture size increases from very small
        # up to source image size or frame height (depend on frame height rule) each time field is updated.
        rule = format.frame_height_rule
        if rule == HeightRule.Exactly:
            return FieldIncludePictureUpdater.fit_to_frame_height(format, imageSize)
        if rule == HeightRule.AtLeast or rule == HeightRule.Auto:
            return imageSize
        raise ArgumentOutOfRangeException()

    @staticmethod
    def adjust_image_size_to_frame_width(format: ParagraphFormat, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        rule = format.frame_height_rule
        if rule == HeightRule.Exactly:
            return FieldIncludePictureUpdater.fit_to_frame_size(format, imageSize)
        if rule == HeightRule.AtLeast or rule == HeightRule.Auto:
            return FieldIncludePictureUpdater.fit_to_frame_width(format, imageSize)
        raise ArgumentOutOfRangeException()

    def adjust_image_size_to_page(self, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        section = self.__field.start.get_ancestor(NodeType.Section)
        return FieldIncludePictureUpdater.fit_width_and_height(
            imageSize, section.page_setup.content_width, section.page_setup.content_height)

    def adjust_image_size_to_shape(self, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        shape = self.__field.start.parent_paragraph.parent_node
        if not isinstance(shape, Shape):
            return imageSize

        return FieldIncludePictureUpdater.fit_width_and_height(imageSize, shape.width, shape.height)

    def adjust_image_size_to_table_cell(self, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        cell = self.__field.start.parent_paragraph.parent_cell
        if cell is None:
            return imageSize

        table = cell.parent_row.parent_table
        if table.allow_auto_fit:
            return imageSize

        cell_format = cell.cell_format
        width = cell_format.width - cell_format.left_padding - cell_format.right_padding
        return FieldIncludePictureUpdater.fit_width(imageSize, width)

    @staticmethod
    def fit_height(imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize, height: float) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        if imageSize.height < height:
            return imageSize

        scale = _float_div(height, imageSize.height)

        return imageSize.scale(scale)

    @staticmethod
    def fit_to_frame_height(paraPr: ParagraphFormat, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        frame_height = paraPr.frame_height
        return FieldIncludePictureUpdater.fit_height(imageSize, frame_height)

    @staticmethod
    def fit_to_frame_size(paraPr: ParagraphFormat, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        return FieldIncludePictureUpdater.fit_width_and_height(
            imageSize, paraPr.frame_width, paraPr.frame_height)

    @staticmethod
    def fit_to_frame_width(paraPr: ParagraphFormat, imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        frame_width = paraPr.frame_width
        return FieldIncludePictureUpdater.fit_width(imageSize, frame_width)

    @staticmethod
    def fit_width(imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize, width: float) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        if imageSize.width < width:
            return imageSize

        scale = _float_div(width, imageSize.width)

        return imageSize.scale(scale)

    @staticmethod
    def fit_width_and_height(imageSize: FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize, width: float, height: float) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        # MS Word behaviour is more difficult. It calculates picture size in same way, but with small deviations (+/- 1 pt).
        if imageSize.width < width and imageSize.height < height:
            return imageSize

        scale = _float_min(_float_div(width, imageSize.width), _float_div(height, imageSize.height))

        return imageSize.scale(scale)

    def get_image_size(self, imageBytes: list[int]) -> FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize:
        size_core = imageutil.get_image_size(imageBytes)
        size = FieldIncludePictureUpdater.FieldIncludePictureUpdaterSize(
            size_core.width_points, size_core.height_points)
        return self.adjust_image_size(size)

    @staticmethod
    def set_default_image_size(shape: Shape) -> None:
        # Word shows empty 3in square picture if the linked image is not found.
        default_image_dimension = 72.0 * 3

        shape.set_width_safe(default_image_dimension)
        shape.set_height_safe(default_image_dimension)

    @overload
    @staticmethod
    def update(field: Field, /) -> FieldUpdateAction: ...
    @overload
    @staticmethod
    def update(self) -> FieldUpdateAction: ...
    @staticmethod
    def update(field: Field = ..., /) -> FieldUpdateAction:
        # Static form: update(field). Instance form: the updater itself is the first argument.
        if isinstance(field, FieldIncludePictureUpdater):
            updater = field
        else:
            updater = FieldIncludePictureUpdater(field, field)

        the_field = updater.__field
        field_code = updater.__field_code

        if not stringutil.has_chars(field_code.source_full_name):
            return FieldUpdateActionInsertErrorMessage(
                the_field, FieldIncludePictureUpdater.__invalid_file_name_error_message)

        shape = Shape(the_field.document, ShapeType.Image)
        FieldIncludePictureUpdater.set_default_image_size(shape)
        shape.wrap_type = WrapType.Inline
        shape.image_data.source_full_name = field_code.source_full_name

        # And try to load it to know image dimensions.
        image_bytes = shape.image_data.load_image_bytes()
        if image_bytes is not None:
            image_size = updater.get_image_size(image_bytes)
            shape.set_width_safe(image_size.width)
            shape.set_height_safe(image_size.height)

            if not field_code.is_linked:
                try:
                    shape.image_data.image_bytes = image_bytes
                except CantCreateBitmapException:
                    if the_field.has_result:
                        return FieldUpdateActionDoNothing(the_field)

                    FieldIncludePictureUpdater.set_default_image_size(shape)
        elif not field_code.is_linked:
            return FieldUpdateActionInsertErrorMessage(
                the_field, FieldIncludePictureUpdater.__invalid_file_name_error_message)

        return FieldUpdateActionApplyResult(the_field, NodeRangeFieldResult(NodeRange(shape, shape)))