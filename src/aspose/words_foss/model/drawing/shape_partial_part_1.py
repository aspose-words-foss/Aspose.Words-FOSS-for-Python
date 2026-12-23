from __future__ import annotations
from aspose.words_foss.model.drawing.core.shapeattr import FillUseShapeAnchor, GeometryPathTextBoxRects
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.words_foss.model.drawing.core.pathrectangle import PathRectangle
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    PathRectangle = _lazy_import(globals(), 'PathRectangle', 'aspose.words_foss.model.drawing.core.pathrectangle', 'PathRectangle')
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


class Shape_partial_part_1:
    @property
    def has_fill_image(self) -> bool:
        return self.can_have_fill_image and arrayutil.has_data(self.fill_core.image_bytes)

    @property
    def ignore_fill(self) -> bool:
        return self.is_connector or self.shape_type == ShapeType.Line

    @property
    def is_texture_rotated(self) -> bool:
        return bool(self.fetch_shape_attr_internal(FillUseShapeAnchor))

    @property
    def text_box_rects(self) -> list[PathRectangle]:
        # Try to get text box rectangle from attributes if specified.
        rects = self.fetch_shape_attr_internal(GeometryPathTextBoxRects)
        if rects is not None and len(rects) > 0:
            return rects

        # Text box rectangle is not specified so return the bounding rectangle of shape
        path_rectangle = PathRectangle()
        path_rectangle.Left = PathValue(-self.coord_origin_x, False)
        path_rectangle.Top = PathValue(-self.coord_origin_y, False)
        path_rectangle.Right = PathValue(self.coord_size_width - self.coord_origin_x, False)
        path_rectangle.Bottom = PathValue(self.coord_size_height - self.coord_origin_y, False)
        return [path_rectangle]

    @text_box_rects.setter
    def text_box_rects(self, value: list[PathRectangle]) -> None:
        self.set_shape_attr_internal(GeometryPathTextBoxRects, value)