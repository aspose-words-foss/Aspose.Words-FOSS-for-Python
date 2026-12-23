from __future__ import annotations

import math
import typing
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.drawing.horizontalalignment import HorizontalAlignment
from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.model.drawing.verticalalignment import VerticalAlignment
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.skia.system.drawing.fontstyle import FontStyle
    from dotnet.drawing import SizeF
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.watermark.imagewatermarkoptions import ImageWatermarkOptions
    from aspose.words_foss.model.drawing.watermark.iwatermarkprovider import IWatermarkProvider
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.watermark.textwatermarkoptions import TextWatermarkOptions
    from aspose.words_foss.model.drawing.watermark.watermarklayout import WatermarkLayout
    from aspose.words_foss.model.drawing.watermark.watermarktype import WatermarkType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FontStyle = _lazy_import(globals(), 'FontStyle', 'aspose.foundation.skia.system.drawing.fontstyle', 'FontStyle')
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ImageWatermarkOptions = _lazy_import(globals(), 'ImageWatermarkOptions', 'aspose.words_foss.model.drawing.watermark.imagewatermarkoptions', 'ImageWatermarkOptions')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    TextWatermarkOptions = _lazy_import(globals(), 'TextWatermarkOptions', 'aspose.words_foss.model.drawing.watermark.textwatermarkoptions', 'TextWatermarkOptions')
    WatermarkLayout = _lazy_import(globals(), 'WatermarkLayout', 'aspose.words_foss.model.drawing.watermark.watermarklayout', 'WatermarkLayout')
    WatermarkType = _lazy_import(globals(), 'WatermarkType', 'aspose.words_foss.model.drawing.watermark.watermarktype', 'WatermarkType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')

if typing.TYPE_CHECKING:
    from skiasharp import SKBitmap


def _divide(numerator: float, denominator: float) -> float:
    # C# float division never throws: a zero divisor gives an infinity or NaN.
    if denominator != 0:
        return numerator / denominator
    if numerator == 0 or math.isnan(numerator):
        return math.nan
    return math.copysign(math.inf, numerator) * math.copysign(1.0, denominator)


def _round_half_away(value: float, digits: int) -> float:
    # Math.Round(value, digits, MidpointRounding.AwayFromZero), computed as .NET does.
    if not abs(value) < 1e16:
        return value
    power = 10.0 ** digits
    fraction, integer = math.modf(value * power)
    if abs(fraction) >= 0.5:
        integer += math.copysign(1.0, fraction)
    return integer / power


class Watermark:
    TextNamePrefix: str = "PowerPlusWaterMarkObject"
    ImageNamePrefix: str = "WordPictureWatermark"

    def __init__(self, doc: Document, watermarkProvider: IWatermarkProvider) -> None:
        self.__doc: Document = doc
        self.__watermark_provider: IWatermarkProvider = watermarkProvider

    def add(self, shape: Shape) -> None:
        self.remove()
        self.__watermark_provider.add(shape)

    def add_watermark(self, watermark: Shape, options: ImageWatermarkOptions, doc: Document) -> None:
        if options is None:
            options = ImageWatermarkOptions()

        self.set_image_size(watermark, options, doc)

        if options.is_washout:
            watermark.image_data.contrast = 0.15
            watermark.image_data.brightness = 0.85

        self.set_general_attributes(watermark, Watermark.ImageNamePrefix)
        self.add(watermark)

    def create_watermark(self, text: str, options: TextWatermarkOptions, doc: Document) -> Shape:
        watermark = Shape(doc, ShapeType.TextPlainText)

        watermark.text_path.text = text
        watermark.text_path.font_family = options.font_family
        watermark.rotation = int(options.layout)

        if options.is_semitrasparent:
            watermark.fill.opacity = 0.5

        self.set_text_size(watermark, options, doc)
        watermark.fill.fore_color = options.color
        watermark.stroke_color = options.color
        watermark.font.size = 1.0

        self.set_general_attributes(watermark, Watermark.TextNamePrefix)

        return watermark

    def get_text_auto_size(self, textSize: SizeF, options: TextWatermarkOptions, doc: Document) -> SizeF:
        page_setup = doc.first_section.page_setup
        max_width = page_setup.content_width
        max_height = page_setup.content_height
        ratio = _divide(textSize.height, textSize.width)

        if options.layout == WatermarkLayout.Diagonal:
            # This calculation will only work for angles of 45, 135, 225, 315 degrees.
            min_side = min(max_height, max_width)
            width = _divide(min_side * math.sqrt(2), 1 + ratio)

            return SizeF(width, width * ratio)

        if textSize.height >= textSize.width:
            return SizeF(_divide(max_height, ratio), max_height)
        return SizeF(max_width, max_width * ratio)

    def remove(self) -> None:
        self.__watermark_provider.remove()

    def set_general_attributes(self, watermark: Shape, name: str) -> None:
        watermark.name = f"{name}{watermark.id}"

        # Place the watermark in the page center.
        watermark.relative_horizontal_position = RelativeHorizontalPosition.Margin
        watermark.relative_vertical_position = RelativeVerticalPosition.Margin
        watermark.wrap_type = WrapType.None_
        watermark.vertical_alignment = VerticalAlignment.Center
        watermark.horizontal_alignment = HorizontalAlignment.Center
        # WORDSNET-24431 MS Word sets this property for a watermark, otherwise the watermark is drawn over
        # header/footer text.
        watermark.behind_text = True

    @overload
    def set_image(self, image: SKBitmap, /) -> None: ...
    @overload
    def set_image(self, image: SKBitmap, options: ImageWatermarkOptions, /) -> None: ...
    @overload
    def set_image(self, imagePath: str, options: ImageWatermarkOptions, /) -> None: ...
    @overload
    def set_image(self, imageStream: typing.IO[bytes], options: ImageWatermarkOptions, /) -> None: ...
    def set_image(self, image: SKBitmap | str | typing.IO[bytes], options: ImageWatermarkOptions = ..., /) -> None:
        if options is Ellipsis:
            options = ImageWatermarkOptions()

        if isinstance(image, str):
            argumentutil.check_not_null(image, "imagePath")
        elif hasattr(image, "read"):
            argumentutil.check_not_null(image, "imageStream")
        else:
            argumentutil.check_not_null(image, "image")

        watermark = Shape(self.__doc, ShapeType.Image)
        watermark.image_data.set_image(image)

        self.add_watermark(watermark, options, self.__doc)

    def set_image_size(self, watermark: Shape, options: ImageWatermarkOptions, doc: Document) -> None:
        scale = options.scale
        initial_width = watermark.image_data.image_size.width_points
        initial_height = watermark.image_data.image_size.height_points

        if options.is_scale_auto:
            page_setup = doc.first_section.page_setup
            max_width = page_setup.content_width
            max_height = page_setup.content_height

            scale = _divide(max_width, initial_width)
            if (initial_height * scale) > max_height:
                scale = _divide(max_height, initial_height)

        watermark.set_width_safe(_round_half_away(initial_width * scale, 2))
        watermark.set_height_safe(_round_half_away(initial_height * scale, 2))

    @overload
    def set_text(self, text: str, /) -> None: ...
    @overload
    def set_text(self, text: str, options: TextWatermarkOptions, /) -> None: ...
    def set_text(self, text: str, options: TextWatermarkOptions = ..., /) -> None:
        if options is Ellipsis:
            options = TextWatermarkOptions()

        self.validate_text(text)
        local_options = TextWatermarkOptions() if options is None else options

        watermark = self.create_watermark(text, local_options, self.__doc)
        self.add(watermark)

    def set_text_size(self, watermark: Shape, options: TextWatermarkOptions, doc: Document) -> None:
        font_size = 1.0 if options.is_auto_size else options.font_size
        dr_font = doc.font_provider.fetch_dr_font(watermark.text_path.font_family, font_size, FontStyle.Regular)
        size = dr_font.get_text_size_points(watermark.text_path.text)

        if options.is_auto_size:
            size = self.get_text_auto_size(size, options, doc)

        watermark.set_width_safe(_round_half_away(size.width, 2))
        watermark.set_height_safe(_round_half_away(size.height, 2))

    @property
    def type_(self) -> WatermarkType:
        watermark = self.__watermark_provider.get()

        if watermark is None:
            return WatermarkType.None_

        # IWatermarkProvider.Get should return the watermark or null.

        if watermark.can_be_text_watermark:
            return WatermarkType.Text

        if watermark.can_be_image_watermark:
            return WatermarkType.Image

        return WatermarkType.None_

    def validate_text(self, text: str) -> None:
        if text is None:
            raise ArgumentNullException("text")

        if stringutil.contains_only_whitespaces(text):
            raise ArgumentOutOfRangeException("text")

        # text.Length counts UTF-16 code units.
        length = sum(2 if ord(ch) > 0xFFFF else 1 for ch in text)
        argumentutil.validate_range(length, 0, 0, 200, 200, True, "text")

    type = type_


from inspect import getattr_static as _static

Watermark.__init__ = _api.keywords(_static(Watermark, '__init__'), False, [['doc', 'watermarkProvider']])
Watermark.set_image = _api.keywords(_static(Watermark, 'set_image'), False, [['image'], ['image', 'options'], ['imagePath', 'options'], ['imageStream', 'options']])
Watermark.set_text = _api.keywords(_static(Watermark, 'set_text'), False, [['text'], ['text', 'options']])
