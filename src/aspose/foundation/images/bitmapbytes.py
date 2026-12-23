from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from skiasharp import SKBitmap


class BitmapBytes:
    def __init__(self, bitmapData: SKBitmap) -> None:
        self.__width: int = bitmapData.width
        self.__height: int = bitmapData.height
        self.__stride: int = BitmapBytes.calculate_stride(bitmapData)
        self.__bytes: list[int] = bitmapData.bytes

    @property
    def bytes(self) -> list[int]:
        return self.__bytes

    @staticmethod
    def calculate_stride(bitmapData: SKBitmap) -> int:
        # we always work with Bitmap.Config.ARGB_8888
        # so we know each pixel is stored on 4 bytes.
        return 4 * bitmapData.width  # must be power of 2?

    @property
    def height(self) -> int:
        return self.__height

    @property
    def stride(self) -> int:
        return self.__stride

    @property
    def width(self) -> int:
        return self.__width