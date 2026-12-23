from __future__ import annotations
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import wraptype
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.drawing.wrapside import WrapSide
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    wraptype = _lazy_import(globals(), 'wraptype', 'aspose.words_foss.model.drawing', 'wraptype')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class ShapePr_partial_part_1:
    @property
    def allow_in_cell(self) -> bool:
        return bool(self.fetch_attr(shapeattr.AllowInCell))

    @property
    def behind_text(self) -> bool:
        return bool(self.fetch_attr(shapeattr.BehindText))

    @staticmethod
    def fetch_default_attr(key: int) -> object:
        from aspose.words_foss.model.drawing.core.shapepr import ShapePr
        return ShapePr._ShapePr__defaults.fetch_attr(key)

    def get_defaults(self) -> AttrCollection:
        from aspose.words_foss.model.drawing.core.shapepr import ShapePr
        return ShapePr._ShapePr__defaults

    @property
    def horizontal_alignment(self) -> HorizontalAlignment:
        return HorizontalAlignment(self.fetch_attr(shapeattr.HorizontalAlignment))

    @property
    def is_inline(self) -> bool:
        return self.wrap_type == wraptype.WrapType.Inline

    @property
    def left(self) -> float:
        return float(self.fetch_attr(shapeattr.Left))

    @property
    def relative_horizontal_position(self) -> RelativeHorizontalPosition:
        return RelativeHorizontalPosition(self.fetch_attr(shapeattr.RelativeHorizontalPosition))

    @property
    def relative_vertical_position(self) -> RelativeVerticalPosition:
        return RelativeVerticalPosition(self.fetch_attr(shapeattr.RelativeVerticalPosition))

    @property
    def top(self) -> float:
        return float(self.fetch_attr(shapeattr.Top))

    @property
    def vertical_alignment(self) -> VerticalAlignment:
        return VerticalAlignment(self.fetch_attr(shapeattr.VerticalAlignment))

    @property
    def wrap_side(self) -> WrapSide:
        return WrapSide(self.fetch_attr(shapeattr.WrapSide))

    @property
    def wrap_type(self) -> WrapType:
        return WrapType(self.fetch_attr(shapeattr.WrapType))

    @property
    def z_order(self) -> int:
        return int(self.fetch_attr(shapeattr.ZOrder))