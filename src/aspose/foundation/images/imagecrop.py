from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import doublepal
    from aspose.foundation.base import mathutil
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from dotnet.drawing import Rectangle
    from dotnet.drawing import RectangleF
else:
    doublepal = _lazy_import(globals(), 'doublepal', 'aspose.foundation.base', 'doublepal')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    Rectangle = _lazy_import(globals(), 'Rectangle', 'dotnet.drawing', 'Rectangle')
    RectangleF = _lazy_import(globals(), 'RectangleF', 'dotnet.drawing', 'RectangleF')


class ImageCrop:
    def __init__(self, cropLeft: float, cropRight: float, cropTop: float, cropBottom: float) -> None:
        self.__crop_left: float = cropLeft
        self.__crop_right: float = cropRight
        self.__crop_top: float = cropTop
        self.__crop_bottom: float = cropBottom

    @property
    def crop_bottom(self) -> float:
        return self.__crop_bottom

    @property
    def crop_left(self) -> float:
        return self.__crop_left

    @property
    def crop_right(self) -> float:
        return self.__crop_right

    @property
    def crop_top(self) -> float:
        return self.__crop_top

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not type(self):
            return False

        other: ImageCrop = obj
        return (mathutil.are_equal(self.__crop_left, other.__crop_left)
                and mathutil.are_equal(self.__crop_right, other.__crop_right)
                and mathutil.are_equal(self.__crop_top, other.__crop_top)
                and mathutil.are_equal(self.__crop_bottom, other.__crop_bottom))

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_dst_negative_crop_rect(self, dstRect: RectangleF) -> RectangleF:
        # Original code by VS.
        base_picture_coeff_x = 1 / (1 - min(0.0, self.__crop_left + self.__crop_right))
        base_picture_coeff_y = 1 / (1 - min(0.0, self.__crop_top + self.__crop_bottom))

        abs_neg_crop_left = -min(0.0, self.__crop_left)
        abs_neg_crop_right = -min(0.0, self.__crop_right)
        abs_neg_crop_top = -min(0.0, self.__crop_top)
        abs_neg_crop_bottom = -min(0.0, self.__crop_bottom)

        dest_left = dstRect.left + dstRect.width * abs_neg_crop_left * base_picture_coeff_x
        dest_right = dstRect.left + dstRect.width * (1 - abs_neg_crop_right * base_picture_coeff_x)
        dest_top = dstRect.top + dstRect.height * abs_neg_crop_top * base_picture_coeff_y
        dest_bottom = dstRect.top + dstRect.height * (1 - abs_neg_crop_bottom * base_picture_coeff_y)

        # The (float) casts of C# are the float32 rounding RectangleF applies to its values.
        return RectangleF.from_ltrb(dest_left, dest_top, dest_right, dest_bottom)

    def get_hash_code(self) -> int:
        # The four hashes are shifted and XORed; the result is a 32-bit int, as in C#.
        value = ((doublepal.get_hash_code(self.__crop_left) >> 1)
                 ^ (doublepal.get_hash_code(self.__crop_right) << 3)
                 ^ (doublepal.get_hash_code(self.__crop_top) << 1)
                 ^ (doublepal.get_hash_code(self.__crop_bottom) >> 3))
        value &= 0xFFFFFFFF
        if value >= 0x80000000:
            value -= 0x100000000
        return value

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_src_full_crop_rect(self, srcRect: RectangleF) -> RectangleF:
        src_cropped_left = srcRect.left + srcRect.width * self.__crop_left
        src_cropped_right = srcRect.left + srcRect.width * (1 - self.__crop_right)
        src_cropped_top = srcRect.top + srcRect.height * self.__crop_top
        src_cropped_bottom = srcRect.top + srcRect.height * (1 - self.__crop_bottom)

        return RectangleF.from_ltrb(src_cropped_left, src_cropped_top, src_cropped_right, src_cropped_bottom)

    def get_src_positive_crop_rect(self, srcRect: Rectangle) -> Rectangle:
        src_cropped_left = srcRect.left + srcRect.width * max(0.0, self.__crop_left)
        src_cropped_right = srcRect.left + srcRect.width * (1 - max(0.0, self.__crop_right))
        src_cropped_top = srcRect.top + srcRect.height * max(0.0, self.__crop_top)
        src_cropped_bottom = srcRect.top + srcRect.height * (1 - max(0.0, self.__crop_bottom))

        return Rectangle.from_ltrb(
            mathutil.double_to_int(src_cropped_left),
            mathutil.double_to_int(src_cropped_top),
            mathutil.double_to_int(src_cropped_right),
            mathutil.double_to_int(src_cropped_bottom),
        )

    @property
    def has_negative_crop(self) -> bool:
        return (self.__crop_left < 0) or (self.__crop_right < 0) or (self.__crop_top < 0) or (self.__crop_bottom < 0)

    @property
    def has_positive_crop(self) -> bool:
        return (self.__crop_left > 0) or (self.__crop_right > 0) or (self.__crop_top > 0) or (self.__crop_bottom > 0)

    @property
    def is_empty(self) -> bool:
        return (self.__crop_left == 0) and (self.__crop_right == 0) and (self.__crop_top == 0) and (self.__crop_bottom == 0)

    @staticmethod
    def is_null_or_empty(crop: ImageCrop) -> bool:
        return (crop is None) or crop.is_empty

    def positively_crop(self, imageBytes: list[int]) -> BitmapPal:

        with BitmapPal(imageBytes) as src_image:
            src_rect = self.get_src_positive_crop_rect(Rectangle(0, 0, src_image.width, src_image.height))
            return src_image.positively_crop(src_rect)