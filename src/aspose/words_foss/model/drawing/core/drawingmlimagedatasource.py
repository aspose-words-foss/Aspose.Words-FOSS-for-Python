from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.iimagedatasource import IImageDataSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.dmlfillablenode import DmlFillableNode
    from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
    from aspose.words_foss.model.drawing.core.imagedatacore import ImageDataCore
    from aspose.words_foss.model.drawing.core import shapeattr
else:
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlFillableNode = _lazy_import(globals(), 'DmlFillableNode', 'aspose.words_foss.model.drawing.core.dml.dmlfillablenode', 'DmlFillableNode')
    DmlPicture = _lazy_import(globals(), 'DmlPicture', 'aspose.words_foss.model.drawing.core.dml.dmlpicture', 'DmlPicture')
    ImageDataCore = _lazy_import(globals(), 'ImageDataCore', 'aspose.words_foss.model.drawing.core.imagedatacore', 'ImageDataCore')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class DrawingMLImageDataSource(IImageDataSource):
    def __init__(self, drawingML: ShapeBase) -> None:
        self.__drawing_ml: ShapeBase = drawingML

    def fetch_blip(self) -> DmlBlipFill:
        blip = self.get_blip_fill()
        if blip is not None:
            return blip

        pict = self.__drawing_ml.dml_node
        if isinstance(pict, DmlPicture):
            pict.blip_fill = DmlBlipFill()

        fillable_node = self.__drawing_ml.dml_node
        if isinstance(fillable_node, DmlFillableNode):
            fillable_node.fill = DmlBlipFill()

        return self.get_blip_fill()

    def get_blip_fill(self) -> DmlBlipFill:
        pict = self.__drawing_ml.dml_node
        if isinstance(pict, DmlPicture):
            return pict.blip_fill

        fillable_node = self.__drawing_ml.dml_node
        if isinstance(fillable_node, DmlFillableNode):
            fill = fillable_node.fill
            if isinstance(fill, DmlBlipFill):
                return fill

        return None

    @property
    def has_image_bytes(self) -> bool:
        blip = self.get_blip_fill()
        if blip is None or blip.blip is None:
            return False

        return blip.blip.has_embed_image

    @property
    def image_bytes(self) -> list[int]:
        blip = self.get_blip_fill()
        if blip is None:
            return None

        return blip.blip.embed_image

    @image_bytes.setter
    def image_bytes(self, value: list[int]) -> None:
        # Create blip fill if possible.
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        blip = self.fetch_blip()
        if blip is not None:
            blip.blip.embed_image = value

        # Set fallback image too.
        fallback = self.__drawing_ml.fallback_shape
        if fallback is not None and fallback.can_have_image:
            fallback.set_shape_attr_internal(
                shapeattr.ImageBytes,
                ImageDataCore.get_image_bytes(value),
            )

    @property
    def source_full_name(self) -> str:
        blip = self.get_blip_fill()
        if blip is None:
            return None

        return blip.blip.image_link

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        blip = self.get_blip_fill()
        if blip is None:
            return

        blip.blip.image_link = value