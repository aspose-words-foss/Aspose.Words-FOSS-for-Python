from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import inlinehelper
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.softedgeformat import SoftEdgeFormat
else:
    inlinehelper = _lazy_import(globals(), 'inlinehelper', 'aspose.words_foss.model.text', 'inlinehelper')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    SoftEdgeFormat = _lazy_import(globals(), 'SoftEdgeFormat', 'aspose.words_foss.model.drawing.softedgeformat', 'SoftEdgeFormat')


class ShapeBase_partial_part_8:
    @property
    def can_have_image(self) -> bool:
        # WORDSNET-19771 We used to think that only Image and Ole shapes can have an image, but it appears
        # more shape types, for example rectangle can have an image. So I changed to include all shape types
        # and exclude only well known ones that cannot have an image.
        if self.shape_type == ShapeType.Group:
            return False
        return True

    def fetch_inherited_run_attr(self, fontAttr: int) -> object:
        return inlinehelper.fetch_inherited_attr(self, fontAttr)

    @property
    def is_delete_revision(self) -> bool:
        return inlinehelper.is_delete_revision(self)

    @property
    def is_group(self) -> bool:
        return self.shape_type == ShapeType.Group

    @property
    def is_insert_revision(self) -> bool:
        return inlinehelper.is_insert_revision(self)

    @property
    def is_move_from_revision(self) -> bool:
        return inlinehelper.is_move_from_revision(self)

    @property
    def is_move_to_revision(self) -> bool:
        return inlinehelper.is_move_to_revision(self)

    @property
    def is_text_box(self) -> bool:
        return self.shape_type == ShapeType.TextBox

    def requires_bounds_recalculation(self) -> bool:
        path_points = self.shape_pr.get_direct_attr(shapeattr.GeometryVertices)
        return (
            (self.shape_type == ShapeType.NonPrimitive)
            and mathutil.is_zero(self.width)
            and mathutil.is_zero(self.height)
            and (path_points is not None)
            and (len(path_points) > 0)
        )

    @property
    def soft_edge(self) -> SoftEdgeFormat:
        if self._ShapeBase__soft_edge_format is None:
            self._ShapeBase__soft_edge_format = SoftEdgeFormat(self)
        return self._ShapeBase__soft_edge_format