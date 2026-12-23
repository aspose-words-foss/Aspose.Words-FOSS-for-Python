from __future__ import annotations

import sys
import typing
from typing import TYPE_CHECKING, overload

from dotnet.collections import SortedList
from dotnet.drawing import Color

from aspose.words_foss.model.formatting.iborderattrsource import IBorderAttrSource
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.foundation.images.imagecrop import ImageCrop
    from aspose.words_foss.model.borders.bordercollection import BorderCollection
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch import DmlBlipFillStretch
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle import DmlPercentageOffsetRectangle
    from aspose.words_foss.model.drawing.core.drawingmlimagedatasource import DrawingMLImageDataSource
    from aspose.words_foss.model.drawing.core.imagedatacore import ImageDataCore
    from aspose.words_foss.model.drawing.core.imagedatasource import ImageDataSource
    from aspose.words_foss.model.drawing.imagesize import ImageSize
    from aspose.words_foss.model.drawing.imagetype import ImageType
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ImageCrop = _lazy_import(globals(), 'ImageCrop', 'aspose.foundation.images.imagecrop', 'ImageCrop')
    BorderCollection = _lazy_import(globals(), 'BorderCollection', 'aspose.words_foss.model.borders.bordercollection', 'BorderCollection')
    BorderType = _lazy_import(globals(), 'BorderType', 'aspose.words_foss.model.borders.bordertype', 'BorderType')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlBlipFillStretch = _lazy_import(globals(), 'DmlBlipFillStretch', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfillstretch', 'DmlBlipFillStretch')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlPercentageOffsetRectangle = _lazy_import(globals(), 'DmlPercentageOffsetRectangle', 'aspose.words_foss.model.drawing.core.dml.fills.dmlpercentageoffsetrectangle', 'DmlPercentageOffsetRectangle')
    DrawingMLImageDataSource = _lazy_import(globals(), 'DrawingMLImageDataSource', 'aspose.words_foss.model.drawing.core.drawingmlimagedatasource', 'DrawingMLImageDataSource')
    ImageDataCore = _lazy_import(globals(), 'ImageDataCore', 'aspose.words_foss.model.drawing.core.imagedatacore', 'ImageDataCore')
    ImageDataSource = _lazy_import(globals(), 'ImageDataSource', 'aspose.words_foss.model.drawing.core.imagedatasource', 'ImageDataSource')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from skiasharp import SKBitmap


class ImageData(IBorderAttrSource):
    ContrastMin: float = 0.0
    ContrastMax: float = 1.0
    BrightnessMin: float = -0.5
    BrightnessMax: float = 0.5
    __image_borders: SortedList[BorderType, int] = SortedList()

    def __init__(self, parent: ShapeBase, doc: Document) -> None:
        self.__borders_cache: BorderCollection | None = None
        self.__parent: ShapeBase = parent
        self.__image_data_core: ImageDataCore = (
            ImageDataCore(doc, ImageDataSource(parent))
            if parent.markup_language == ShapeMarkupLanguage.Vml
            else ImageDataCore(doc, DrawingMLImageDataSource(parent))
        )

    @classmethod
    def _static_init(cls) -> None:
        cls.__image_borders.add(BorderType.Top, shapeattr.BorderTop)
        cls.__image_borders.add(BorderType.Left, shapeattr.BorderLeft)
        cls.__image_borders.add(BorderType.Bottom, shapeattr.BorderBottom)
        cls.__image_borders.add(BorderType.Right, shapeattr.BorderRight)

    @property
    def bi_level(self) -> bool:
        return self.__parent.graphic_data.bi_level

    @bi_level.setter
    def bi_level(self, value: bool) -> None:
        self.__parent.graphic_data.bi_level = value

    @property
    def borders(self) -> BorderCollection:
        if self.__borders_cache is None:
            self.__borders_cache = BorderCollection(self)
        return self.__borders_cache

    @property
    def brightness(self) -> float:
        return self.__parent.graphic_data.brightness

    @brightness.setter
    def brightness(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.__parent.graphic_data.brightness = value

    @staticmethod
    def brightness_to_percent(escherBrightness: float) -> float:
        if escherBrightness < ImageData.BrightnessMin or escherBrightness > ImageData.BrightnessMax:
            raise ArgumentOutOfRangeException("escherBrightness")
        return escherBrightness + 0.5

    @property
    def chroma_key(self) -> Color:
        return self.chroma_key_internal.to_native_color()

    @chroma_key.setter
    def chroma_key(self, value: Color) -> None:
        self.chroma_key_internal = DrColor.from_native_color(value)

    @property
    def chroma_key_internal(self) -> DrColor:
        return self.fetch_attr(shapeattr.ImageTransparent)

    @chroma_key_internal.setter
    def chroma_key_internal(self, value: DrColor) -> None:
        self.set_attr(shapeattr.ImageTransparent, value)

    @property
    def contrast(self) -> float:
        return self.__parent.graphic_data.contrast

    @contrast.setter
    def contrast(self, value: float) -> None:
        if value < 0.0 or value > 1.0:
            raise ArgumentOutOfRangeException("value")
        self.__parent.graphic_data.contrast = value

    @staticmethod
    def contrast_to_percent(escherContrast: float) -> float:
        # WORDSNET-18766: contrast values outside 0..1 are processed normally,
        # so no check against ContrastMin here.
        if escherContrast <= 1.0:
            return escherContrast / 2
        else:
            return (escherContrast - 0.5) / escherContrast

    @property
    def crop_bottom(self) -> float:
        return self.__parent.graphic_data.crop_bottom

    @crop_bottom.setter
    def crop_bottom(self, value: float) -> None:
        self.__parent.graphic_data.crop_bottom = value

    @property
    def crop_left(self) -> float:
        return self.__parent.graphic_data.crop_left

    @crop_left.setter
    def crop_left(self, value: float) -> None:
        self.__parent.graphic_data.crop_left = value

    @property
    def crop_right(self) -> float:
        return self.__parent.graphic_data.crop_right

    @crop_right.setter
    def crop_right(self, value: float) -> None:
        self.__parent.graphic_data.crop_right = value

    @property
    def crop_top(self) -> float:
        return self.__parent.graphic_data.crop_top

    @crop_top.setter
    def crop_top(self, value: float) -> None:
        self.__parent.graphic_data.crop_top = value

    def fetch_attr(self, key: int) -> object:
        return self.__parent.fetch_shape_attr_internal(key)

    def fetch_inherited_border_attr(self, key: int) -> object:
        return self.__parent.fetch_inherited_shape_attr_internal(key)

    @property
    def file_format(self) -> FileFormat:
        return self.__image_data_core.file_format

    def fit_image_to_shape(self) -> None:
        if self.__parent.markup_language == ShapeMarkupLanguage.Dml:
            dml_node = self.__parent.dml_node
            if dml_node is None:
                return

            blip_fill = None
            dml_node_type = dml_node.dml_node_type
            if dml_node_type == DmlNodeType.Picture:
                # (DmlPicture)dmlNode
                blip_fill = dml_node.blip_fill
            elif dml_node_type == DmlNodeType.WordprocessingShape:
                # (DmlShape)dmlNode, then Fill as DmlBlipFill
                fill = dml_node.fill
                blip_fill = fill if isinstance(fill, DmlBlipFill) else None
            else:
                return

            if blip_fill is None:
                return

            image_size = self.image_size
            if (mathutil.are_equal(self.__parent.width, 0)
                    or mathutil.are_equal(self.__parent.height, 0)
                    or not image_size.is_valid):
                return

            shape_ratio = self.__parent.width / self.__parent.height
            image_ratio = float(image_size.width_pixels) / image_size.height_pixels
            if mathutil.are_equal(shape_ratio, image_ratio):
                return

            stretch = DmlBlipFillStretch()
            if shape_ratio > image_ratio:
                # Offsets are at left and right.
                image_relative_width = image_ratio / shape_ratio
                offset = (1 - image_relative_width) / 2
                stretch.fill_rectangle = DmlPercentageOffsetRectangle(offset, 0, offset, 0)
            else:
                # Offsets are at top and bottom.
                image_relative_height = shape_ratio / image_ratio
                offset = (1 - image_relative_height) / 2
                stretch.fill_rectangle = DmlPercentageOffsetRectangle(0, offset, 0, offset)

            blip_fill.blip_fill_mode = stretch
        else:
            # A VML shape can have two defined images: a shape main image and a fill image.
            # The shape main image is converted into a fill image.
            # (Shape)mParent: the parent of a VML image data is the Shape itself.
            shape = self.__parent
            image_bytes = self.image_bytes
            if image_bytes is not None and len(image_bytes) > 0:
                shape.replace_vml_image_data_with_fill()
            shape.fill_core.lock_aspect_ratio = True

    def get_crop(self) -> ImageCrop:
        return ImageCrop(self.crop_left, self.crop_right, self.crop_top, self.crop_bottom)

    def get_direct_border_attr(self, key: int) -> object:
        return self.__parent.get_direct_shape_attr_internal(key)

    @property
    def gray_scale(self) -> bool:
        return self.__parent.graphic_data.gray_scale

    @gray_scale.setter
    def gray_scale(self, value: bool) -> None:
        self.__parent.graphic_data.gray_scale = value

    @property
    def has_image(self) -> bool:
        return self.__image_data_core.has_image

    @property
    def has_image_bytes(self) -> bool:
        return self.__image_data_core.has_image_bytes

    @property
    def image_bytes(self) -> list[int]:
        return self.__image_data_core.image_bytes

    @image_bytes.setter
    def image_bytes(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        self.__image_data_core.image_bytes = value

    @property
    def image_size(self) -> ImageSize:
        return self.__image_data_core.image_size

    @property
    def image_type(self) -> ImageType:
        return self.__image_data_core.image_type

    @property
    def is_chroma_key_specified(self) -> bool:
        return self.__parent.get_direct_shape_attr_internal(shapeattr.ImageTransparent) is not None

    @property
    def is_link(self) -> bool:
        return self.__image_data_core.is_link

    @property
    def is_link_only(self) -> bool:
        return self.__image_data_core.is_link_only

    def load_image_bytes(self) -> list[int]:
        return self.__image_data_core.load_image_bytes()

    @staticmethod
    def percent_to_brightness(percent: float) -> float:
        if percent < 0.0 or percent > 1.0:
            raise ArgumentOutOfRangeException("percent")
        return percent - 0.5

    @staticmethod
    def percent_to_contrast(percent: float) -> float:
        if percent < 0.0 or percent > 1.0:
            raise ArgumentOutOfRangeException("percent")
        if percent <= 0.5:
            return percent * 2
        else:
            if percent < 1.0:
                return 0.5 / (1.0 - percent)
            else:
                return sys.float_info.max

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return ImageData.__image_borders

    @overload
    def save(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def save(self, fileName: str, /) -> None: ...
    def save(self, stream: typing.IO[bytes] | str, /) -> None:
        self.__image_data_core.save(stream)

    def set_attr(self, key: int, value: object) -> None:
        self.__parent.set_shape_attr_internal(key, value)

    def set_border_attr(self, key: int, value: object) -> None:
        self.set_attr(key, value)

    @overload
    def set_image(self, image: SKBitmap, /) -> None: ...
    @overload
    def set_image(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def set_image(self, fileName: str, /) -> None: ...
    def set_image(self, image: SKBitmap | typing.IO[bytes] | str, /) -> None:
        self.__image_data_core.set_image(image)

    def set_image_safe(self, bytes: list[int]) -> bool:
        return self.__image_data_core.set_image_safe(bytes)

    @property
    def source_full_name(self) -> str:
        return self.__image_data_core.source_full_name

    @source_full_name.setter
    def source_full_name(self, value: str) -> None:
        self.__image_data_core.source_full_name = value

    @property
    def title(self) -> str:
        return self.fetch_attr(shapeattr.ImageTitle)

    @title.setter
    def title(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.set_attr(shapeattr.ImageTitle, value)

    def to_byte_array(self) -> list[int]:
        return self.__image_data_core.to_byte_array()

    def to_image(self) -> SKBitmap:
        return self.__image_data_core.to_image()

    def to_stream(self) -> typing.IO[bytes]:
        return self.__image_data_core.to_stream()

    image_bytes = _api.as_bytes(image_bytes)
    to_byte_array = _api.as_bytes(to_byte_array)


ImageData._static_init()


from inspect import getattr_static as _static

ImageData.save = _api.keywords(_static(ImageData, 'save'), False, [['stream'], ['fileName']])
ImageData.set_image = _api.keywords(_static(ImageData, 'set_image'), False, [['image'], ['stream'], ['fileName']])
