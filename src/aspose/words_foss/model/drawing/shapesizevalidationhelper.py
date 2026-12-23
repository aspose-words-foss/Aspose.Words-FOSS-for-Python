from __future__ import annotations
import math
from aspose.foundation.base import convertutilcore
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import sectattr
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.drawing.sized import SizeD
else:
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')

MaxShapeSize: float = convertutilcore.MaxSizePoint
MinShapeSize: float = convertutilcore.MinSizePoint
__default_chart_width: float = 432.0
__default_chart_height: float = 252.0


def _ieee_divide(a: float, b: float) -> float:
    # IEEE division as C# does it: a zero divisor gives infinity or NaN, not an exception.
    if b != 0:
        return a / b
    if a == 0 or math.isnan(a):
        return math.nan
    negative = (a < 0) != (math.copysign(1.0, b) < 0)
    return -math.inf if negative else math.inf


def get_container_size(shape: 'ShapeBase', parentParagraph: Paragraph) -> SizeD:
    target_size = SizeD()

    # MS Word scales large images to parent shape or page size.
    # So first try to get parent shape (TextBox).
    parent_shape = parentParagraph.get_ancestor(NodeType.Shape)
    parent_cell = parentParagraph.get_ancestor(NodeType.Cell)
    if parent_shape is not None:
        target_size.width = parent_shape.width
        target_size.height = parent_shape.height
    elif parent_cell is not None:
        # andrnosk: WORDSNET-10174 MS Word scales large images to parent cells.
        # We do the same but only when PreferredWidth is set. See the IsScaleRequired() method.
        cell_format = parent_cell.cell_format
        if cell_format.preferred_width.is_fixed:
            target_size.width = (cell_format.preferred_width.value
                                 - cell_format.left_padding
                                 - cell_format.right_padding)
        else:
            target_size.width = parent_cell.cell_format.width

        target_size.height = MaxShapeSize
    else:
        # WORDSNET-10718 MS Word scales to the narrowest column regardless in which column this shape resides.
        page_min_content_size = get_page_min_content_size(shape, parentParagraph)
        if not page_min_content_size.is_empty:
            target_size = page_min_content_size

    return target_size


def get_left_related_to_page(shape: 'ShapeBase', pageSetup: PageSetup) -> float:
    # Same behavior as in Layout dialog of MS Word
    position = shape.relative_horizontal_position
    if position == RelativeHorizontalPosition.Margin:
        return shape.left + pageSetup.content_left
    if position in (RelativeHorizontalPosition.Page,
                    RelativeHorizontalPosition.LeftMargin,
                    RelativeHorizontalPosition.InsideMargin):
        return shape.left
    if position in (RelativeHorizontalPosition.Column,
                    RelativeHorizontalPosition.Character):
        return shape.left + pageSetup.content_left  # unknown now
    if position in (RelativeHorizontalPosition.RightMargin,
                    RelativeHorizontalPosition.OutsideMargin):
        return shape.left + pageSetup.content_right
    return shape.left + pageSetup.content_left


def get_page_min_content_size(shape: 'ShapeBase', parentParagraph: Paragraph) -> SizeD:
    parent_section = parentParagraph.get_ancestor(NodeType.Section)
    if parent_section is None:
        return SizeD()

    ps = parent_section.page_setup

    left_on_page = get_left_related_to_page(shape, ps)
    top_on_page = get_top_related_to_page(shape, ps)

    tolerance = convertutilcore.mm_to_point(1)  # 1 mm
    is_outside_margins = (ps.content_left - left_on_page > tolerance
                          or ps.content_top - top_on_page > tolerance)

    # WORDSNET-12462 If a shape is placed inside page margins, scale it to be inside them,
    # if a shape is placed outside page margins, scale it to be inside page.
    allowed_width = (ps.page_width - left_on_page) if is_outside_margins else (ps.content_right - left_on_page)
    allowed_height = (ps.page_height - top_on_page) if is_outside_margins else (ps.content_bottom - top_on_page)

    text_columns = parent_section.sect_pr[sectattr.Columns]
    if text_columns is not None:
        i = 0
        while i < text_columns.count:
            col_width = text_columns[i].width
            if not mathutil.is_zero(col_width):
                allowed_width = min(allowed_width, col_width)
            i += 1

    return SizeD(allowed_width, allowed_height)


def get_scaled_image_size(shape: 'ShapeBase', width: float, height: float, imageSize: SizeD, rotationAng: float) -> SizeD:
    imageSize = get_shape_image_size(shape, width, height, imageSize)

    scale_required = is_scale_required(shape, width, height, imageSize)
    container_size = (
        get_container_size(shape, shape.get_ancestor(NodeType.Paragraph))
        if scale_required
        else SizeD(MaxShapeSize, MaxShapeSize)
    )

    imageSize = scale_to_fit_container(imageSize, container_size, rotationAng)

    return imageSize


def get_shape_image_size(shape: 'ShapeBase', width: float, height: float, imageSize: SizeD) -> SizeD:
    if width > 0 and height > 0:
        return SizeD(width, height)

    if imageSize is not None:
        return imageSize

    image_size_core = shape.get_shape_image_size()
    image_width = image_size_core.width_points if width <= 0 else width
    image_height = image_size_core.height_points if height <= 0 else height

    return SizeD(image_width, image_height)


def get_top_related_to_page(shape: 'ShapeBase', pageSetup: PageSetup) -> float:
    # Same behavior as in Layout dialog of MS Word
    position = shape.relative_vertical_position
    if position == RelativeVerticalPosition.Margin:
        return shape.top + pageSetup.content_top
    if position in (RelativeVerticalPosition.Page,
                    RelativeVerticalPosition.TopMargin,
                    RelativeVerticalPosition.InsideMargin):
        return shape.top
    if position in (RelativeVerticalPosition.Paragraph,
                    RelativeVerticalPosition.Line):
        return shape.top + pageSetup.content_top  # unknown now
    if position in (RelativeVerticalPosition.BottomMargin,
                    RelativeVerticalPosition.OutsideMargin):
        return shape.top + pageSetup.content_bottom
    return shape.top + pageSetup.content_top


def is_exceeds_max_shape_size(size: SizeD) -> bool:
    return size.width >= MaxShapeSize or size.height >= MaxShapeSize


def is_scale_required(shape: 'ShapeBase', width: float, height: float, imageSize: SizeD) -> bool:
    # If width and height is more than zero, then size was requested explicitly
    # and we should use this explicitly specified size for image
    # and shouldn't scale it to fit in container.
    if width > 0 and height > 0:
        return False

    # WORDSNET-21405 Requires scaling if the container is a textbox.
    parent_shape = shape.get_ancestor(NodeType.Shape)
    if parent_shape is not None and parent_shape.is_text_box:
        return True

    # Otherwise we should use size from the image data and check if scale is required for it.
    scale_required = False

    # Since to scale the shape we need to know the container size, we should make sure shape has a parent.
    if shape.parent_node is not None:
        parent_cell = shape.get_ancestor(NodeType.Cell)
        if is_exceeds_max_shape_size(imageSize):
            # WORDSNET-20267 If table width is Auto then there is no container width to scale.
            if parent_cell is None or not parent_cell.parent_table.allow_auto_fit:
                scale_required = True
        else:
            # andrnosk: WORDSNET-10174 MS Word scales large images to parent cells.
            # We do the same but only when PreferredWidth is set.
            if parent_cell is not None:
                if not parent_cell.parent_table.allow_auto_fit:
                    preferred_cell_width = parent_cell.cell_format.preferred_width
                    if preferred_cell_width.is_fixed and imageSize.width > preferred_cell_width.value:
                        scale_required = True
            else:
                # WORDSNET-10718 MS Word scales large images to fit on page.
                # It scales to the narrowest column regardless in which column this shape resides.
                # WORDSNET-18016 Shape might be inside SDT.
                page_min_content_size = get_page_min_content_size(shape, shape.get_ancestor(NodeType.Paragraph))
                if imageSize.is_exceeds(page_min_content_size) and not page_min_content_size.is_empty:
                    scale_required = True

    return scale_required


def scale_to_fit_container(imageSize: SizeD, containerSize: SizeD, rotationAng: float) -> SizeD:
    # Check container size is valid.
    if containerSize.is_empty:
        return imageSize

    # If imageSize is empty - it is Chart, lets take default chart size and scale it to fit container.
    if imageSize.is_empty:
        imageSize = SizeD(__default_chart_width, __default_chart_height)
    # If image dimensions do not exceed container dimensions, then nothing to scale.
    elif imageSize.width <= containerSize.width and imageSize.height <= containerSize.height:
        return imageSize

    scaled_size = SizeD()

    angle = mathutil.double_to_int(mathutil.normalize_angle(rotationAng))
    container_height = containerSize.height
    container_width = containerSize.width

    if angle == 90 or angle == 270:
        container_height = containerSize.width
        container_width = containerSize.height

    ratio_width = _ieee_divide(imageSize.width, container_width)
    ratio_height = _ieee_divide(imageSize.height, container_height)

    if ratio_width > ratio_height:
        scaled_size.height = container_height * _ieee_divide(ratio_height, ratio_width)
        scaled_size.width = container_width
    else:
        scaled_size.width = container_width * _ieee_divide(ratio_width, ratio_height)
        scaled_size.height = container_height

    return scaled_size


def validate_dimension(shape: 'ShapeBase', value: float, isThrow: bool, dimension: str) -> float:
    if value < 0:
        if isThrow:
            raise ArgumentOutOfRangeException("value", f"Shape {dimension} cannot be less than 0.")
        return 0.0
    elif value > MaxShapeSize and shape.is_top_level:
        # RK While the shape is not added to the model we cannot really validate properly, therefore
        # we allow any values. It's okay, they will be validated by DocumentValidator on save.
        if shape.parent_node is None:
            return value

        if isThrow:
            raise ArgumentOutOfRangeException(
                "value",
                f"Shape {dimension} cannot be greater than {formatterpal.double_to_str(MaxShapeSize)} points.")
        else:
            return MinShapeSize
    else:
        return value