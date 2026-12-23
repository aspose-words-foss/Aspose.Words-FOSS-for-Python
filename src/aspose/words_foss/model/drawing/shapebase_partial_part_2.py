from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml import dmlutilcore
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapetypelibrary
    from aspose.foundation.drawing import geometryutil
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype import DmlChartUserShapeAnchorType
    from dotnet.drawing import PointF
    from dotnet.drawing import RectangleF
    from dotnet.drawing import Size
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
else:
    dmlutilcore = _lazy_import(globals(), 'dmlutilcore', 'aspose.words_foss.model.drawing.core.dml', 'dmlutilcore')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapetypelibrary = _lazy_import(globals(), 'shapetypelibrary', 'aspose.words_foss.model.drawing', 'shapetypelibrary')
    geometryutil = _lazy_import(globals(), 'geometryutil', 'aspose.foundation.drawing', 'geometryutil')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapePr = _lazy_import(globals(), 'ShapePr', 'aspose.words_foss.model.drawing.core.shapepr', 'ShapePr')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


def _float_to_int32(value: float) -> int:
    if value != value:
        return 0
    if value >= 2147483647:
        return 2147483647
    if value <= -2147483648:
        return -2147483648
    return int(value)


class ShapeBase_partial_part_2:
    @property
    def anchor_type(self) -> DmlChartUserShapeAnchorType:
        return self._ShapeBase__anchor_type

    @anchor_type.setter
    def anchor_type(self, value: DmlChartUserShapeAnchorType) -> None:
        self._ShapeBase__anchor_type = value

    @staticmethod
    def convert_path_point_to_point_f(pathPoints: list[PathPoint]) -> list[PointF]:
        if pathPoints is not None and len(pathPoints) > 0:
            pointF = [PointF.empty] * len(pathPoints)
            for i in range(len(pathPoints)):
                pathPoint = pathPoints[i]
                pointF[i] = PointF(pathPoint.x.value, pathPoint.y.value)
            return pointF
        return None

    @property
    def coord_size(self) -> Size:
        return Size(self.coord_size_width, self.coord_size_height)

    @coord_size.setter
    def coord_size(self, value: Size) -> None:
        # Zero width or height is allowed; a negative one is not.
        if value.width < 0 or value.height < 0:
            raise ArgumentOutOfRangeException(
                "value",
                "Local coordinate space size cannot be less than zero.")
        self.set_coord_size_safe(value)

    @property
    def coord_size_height(self) -> int:
        return self.graphic_data.coord_size_height

    @property
    def coord_size_width(self) -> int:
        return self.graphic_data.coord_size_width

    @property
    def dml_node(self) -> "DmlNode":
        return self._ShapeBase__dml_node

    @dml_node.setter
    def dml_node(self, value: "DmlNode") -> None:
        if value is not None:
            value.set_drawing_ml(self)
        self._ShapeBase__dml_node = value
        self._ShapeBase__graphic_data = self._ShapeBase__dml_node

    @property
    def dml_shape(self) -> "DmlShape":
        from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape

        if self._ShapeBase__dml_shape is not None:
            return self._ShapeBase__dml_shape

        node = self.dml_node
        self._ShapeBase__dml_shape = node if isinstance(node, DmlShape) else None
        return self._ShapeBase__dml_shape

    @property
    def effective_coord_size(self) -> Size:
        if self.coord_size_width > 0 and self.coord_size_height > 0:
            return self.coord_size

        effective = self._ShapeBase__effective_coord_size
        if effective.width == 0 and effective.height == 0:
            # Gets the bounding rectangle.
            bounding_rect = self.get_path_bounding_rect()

            # No path, or a zero dimension: assume a 1x1 rectangle.
            if bounding_rect.height <= 0 or bounding_rect.width <= 0:
                bounding_rect = RectangleF(0, 0, 1, 1)

            width = (_float_to_int32(bounding_rect.width)
                     if self.coord_size_width <= 0
                     else self.coord_size_width)
            height = (_float_to_int32(bounding_rect.height)
                      if self.coord_size_height <= 0
                      else self.coord_size_height)
            self._ShapeBase__effective_coord_size = Size(width, height)

        return self._ShapeBase__effective_coord_size

    @property
    def effective_coord_size_height(self) -> int:
        return self.effective_coord_size.height

    @property
    def effective_coord_size_width(self) -> int:
        return self.effective_coord_size.width

    @property
    def fallback_shape(self) -> "ShapeBase":
        from aspose.words_foss.model.drawing.shapebase import ShapeBase

        if self.fall_back is None:
            return None
        child = self.fall_back.first_child
        return child if isinstance(child, ShapeBase) else None

    def fetch_inherited_shape_attr(self, key: int) -> object:
        parent_pr = shapetypelibrary.get_shape_type_pr(self.shape_type)

        # Shape types without VML definitions resolve to the default value.
        if parent_pr is not None:
            return parent_pr.fetch_attr(key)
        return ShapePr.fetch_default_attr(key)

    def fetch_inherited_shape_attr_internal(self, key: int) -> object:
        return self.fetch_inherited_shape_attr(key)

    @property
    def from_(self) -> PointF:
        return self._ShapeBase__from

    @from_.setter
    def from_(self, value: PointF) -> None:
        self._ShapeBase__from = value

    def get_path_bounding_rect(self) -> RectangleF:
        path_points = self.shape_pr.get_direct_attr(shapeattr.GeometryVertices)

        point_f = self.convert_path_point_to_point_f(path_points)

        if point_f is None:
            return RectangleF.empty

        return geometryutil.get_bounds(point_f)

    @property
    def is_dml_shape(self) -> bool:
        return self.dml_shape is not None

    @property
    def is_fallback(self) -> bool:
        return self._ShapeBase__is_fallback

    @is_fallback.setter
    def is_fallback(self, value: bool) -> None:
        self._ShapeBase__is_fallback = value

    @property
    def layout_flow(self) -> LayoutFlow:
        if self.markup_language == ShapeMarkupLanguage.Dml:
            dml_shape = self.dml_shape
            if dml_shape is not None:
                return dmlutilcore.dml_to_text_vertical_type(
                    dml_shape.text_body_pr.text_orientation,
                    dml_shape.normal_east_asian_flow)
            return LayoutFlow.Horizontal

        return LayoutFlow(self.shape_pr.fetch_attr(shapeattr.TextboxLayoutFlow))

    @property
    def linked_textbox_seq(self) -> int:
        return self._ShapeBase__linked_textbox_seq

    @linked_textbox_seq.setter
    def linked_textbox_seq(self, value: int) -> None:
        self._ShapeBase__linked_textbox_seq = value

    def set_coord_size_safe(self, value: Size) -> None:
        self.graphic_data.set_coord_size_safe(value)

    @property
    def to(self) -> PointF:
        return self._ShapeBase__to

    @to.setter
    def to(self, value: PointF) -> None:
        self._ShapeBase__to = value