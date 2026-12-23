from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


def is_shape_floating(shapeBase: ShapeBase) -> bool:
    return shapeBase.wrap_type == WrapType.None_


def is_shape_renderable(shapeBase: ShapeBase) -> bool:
    # Non-top level shapes will be rendered as parts of corresponding group shapes.
    return shapeBase.is_top_level and not shapeBase.hidden and not shapeBase.font.hidden