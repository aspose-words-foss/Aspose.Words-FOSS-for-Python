from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.images.bitmapbytes import BitmapBytes
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.io.bitwriter import BitWriter
    from skiasharp import SKAlphaType
    from skiasharp import SKBitmap
    from skiasharp import SKColorType
    from skiasharp import SKImageInfo
else:
    BitmapBytes = _lazy_import(globals(), 'BitmapBytes', 'aspose.foundation.images.bitmapbytes', 'BitmapBytes')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    BitWriter = _lazy_import(globals(), 'BitWriter', 'aspose.foundation.io.bitwriter', 'BitWriter')
    SKAlphaType = _lazy_import(globals(), 'SKAlphaType', 'skiasharp', 'SKAlphaType')
    SKBitmap = _lazy_import(globals(), 'SKBitmap', 'skiasharp', 'SKBitmap')
    SKColorType = _lazy_import(globals(), 'SKColorType', 'skiasharp', 'SKColorType')
    SKImageInfo = _lazy_import(globals(), 'SKImageInfo', 'skiasharp', 'SKImageInfo')


def _checked_index(values, index: int) -> int:
    # C# throws IndexOutOfRangeException for an index outside the array; Python would
    # count a negative index from the end instead of raising.
    if not 0 <= index < len(values):
        raise IndexError("Index was outside the bounds of the array.")
    return index


class BitonalConverter:
    __threshold: int = 127

    def __init__(self) -> None:
        self.__inverse_colors: bool = False

    def convert_bitmap_line(self, bitmapBytes: BitmapBytes, writer: BitWriter, byteOffset: int) -> None:
        data = bitmapBytes.bytes
        for _ in range(bitmapBytes.width):
            # Pixel brightness: the average of the first three bytes of the BGRA pixel
            # (Blue, Green, Red). WORDSNET-16704 - in SkiaSharp the average of the colour
            # components is compared with the 127 threshold, which gives the result of
            # .NET System.Drawing.
            pixel_total = (
                data[_checked_index(data, byteOffset + 0)]
                + data[_checked_index(data, byteOffset + 1)]
                + data[_checked_index(data, byteOffset + 2)]
            ) // 3

            should_write_one = (
                pixel_total >= self.__threshold
                if self.__inverse_colors
                else pixel_total < self.__threshold
            )
            if should_write_one:
                writer.write_one_in_current_bit()

            writer.move_to_next_bit()
            byteOffset += 4

    @overload
    def convert_to_bitonal(self, original: SKBitmap, /) -> SKBitmap: ...
    @overload
    def convert_to_bitonal(self, original: SKBitmap, invert: bool, /) -> SKBitmap: ...
    def convert_to_bitonal(self, original: SKBitmap, invert: bool = ..., /) -> SKBitmap:
        if invert is ...:
            invert = False
        self.__inverse_colors = invert
        # This is workaround, it is required to implement real conversion to 1bpp. See WORDSNET-16706.
        one_bpp_bytes = self.convert_to_bitonal_bytes(original)
        return self.create_bitmap_from_1_bpp_bytes(one_bpp_bytes, original.width, original.height)

    def convert_to_bitonal_bytes(self, original: SKBitmap) -> list[int]:
        bitmap_bytes = self.get_bitmap_bytes_argb(original)
        bytes_per_line = bitmap_bytes.width // 8 + (1 if bitmap_bytes.width % 8 > 0 else 0)
        return self.create_bitonal_image_bytes(bitmap_bytes, bytes_per_line)

    @staticmethod
    def create_bitmap_from_1_bpp_bytes(oneBppBytes: list[int], width: int, height: int) -> SKBitmap:
        bytes_per_line = width // 8 + (1 if width % 8 > 0 else 0)

        # In SkiaSharp there is no way to create 1bpp image, so use 8bit gray-scale instead.
        info = SKImageInfo(width, height, SKColorType.Gray8, SKAlphaType.Opaque)
        destination = SKBitmap(info)

        # 1bpp data cannot be directly written to Gray8 image, it is required to convert them to gray.
        gray_data = bytearray(width * height)
        for y in range(height):
            for x in range(width):
                index = y * width + x
                byte_index = y * bytes_per_line + x // 8
                bit_index = x % 8

                b = oneBppBytes[_checked_index(oneBppBytes, byte_index)]
                bit_is_set = ((b >> (7 - bit_index)) & 0x01) > 0
                gray_data[_checked_index(gray_data, index)] = 0 if bit_is_set else 255

        # The C# pins grayData and gives the pixels its address: the view is over the
        # bytearray, and Free() does nothing.
        pixels = memoryview(gray_data)
        destination.install_pixels(info, pixels, info.row_bytes, lambda addr, ctx: None)

        return destination

    def create_bitonal_image_bytes(self, bitmapBytes: BitmapBytes, bytesPerLine: int) -> list[int]:
        image_size = bytesPerLine * bitmapBytes.height  # Align image rows on bytes
        result = [0] * image_size
        writer = BitWriter(result)

        # Iterate lines
        for y in range(bitmapBytes.height):
            source_index = y * bitmapBytes.stride
            writer.byte_index = y * bytesPerLine
            self.convert_bitmap_line(bitmapBytes, writer, source_index)

        writer.flush()
        return result

    @staticmethod
    def get_bitmap_bytes_argb(original: SKBitmap) -> BitmapBytes:
        # If original bitmap is not already in 32 BPP, ARGB format, then convert
        if original.color_type != BitmapPal.DefaultColorType:
            with original.copy(BitmapPal.DefaultColorType) as source:  # must be mutable
                return BitmapBytes(source)
        else:
            return BitmapBytes(original)