from __future__ import annotations
from aspose.words_foss.model.drawing.core.iimagedatasource import IImageDataSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.common import compresseddata
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    compresseddata = _lazy_import(globals(), 'compresseddata', 'aspose.foundation.common', 'compresseddata')


class ImageDataSource(IImageDataSource):
    def __init__(self, parent: IShapeAttrSource) -> None:
        self.__parent: IShapeAttrSource = parent

    @property
    def has_image_bytes(self) -> bool:
        return arrayutil.has_data(self.__parent.fetch_shape_attr(shapeattr.ImageBytes))

    @property
    def image_bytes(self) -> list[int]:
        image_bytes = self.__parent.fetch_shape_attr(shapeattr.ImageBytes)
        return compresseddata.get_data(image_bytes)

    @image_bytes.setter
    def image_bytes(self, value: list[int]) -> None:
        if value is None or len(value) == 0:
            self.__parent.remove_shape_attr(shapeattr.ImageBytes)
        else:
            self.__parent.set_shape_attr(shapeattr.ImageBytes, value)

    @property
    def source_full_name(self) -> str:
        return self.__parent.fetch_shape_attr(shapeattr.ImageSourceFullName)

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__parent.set_shape_attr(shapeattr.ImageSourceFullName, value)