from aspose.foundation.skia.images.pal.graphics.awt.image.awtcomponentsamplemodel import AwtComponentSampleModel
from aspose.foundation.skia.images.pal.graphics.awt.image.awtdatabuffertype import AwtDataBufferType
from aspose.foundation.skia.images.pal.graphics.awt.image.awtmultipixelpackedsamplemodel import AwtMultiPixelPackedSampleModel
from aspose.foundation.skia.images.pal.graphics.awt.image.awtsamplemodel import AwtSampleModel
from aspose.foundation.skia.images.pal.graphics.awt.image.awtsinglepixelpackedsamplemodel import AwtSinglePixelPackedSampleModel
from dotnet.exceptions import (
    IndexOutOfRangeException,
    IOException,
    OverflowException,
)


def _wrap32(value: int) -> int:
    # C# int arithmetic is unchecked: a result wraps to 32 bits.
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _shl32(value: int, count: int) -> int:
    # C# masks an int shift count to its low 5 bits; the result wraps.
    return _wrap32(value << (count & 31))


def _div32(num: int, den: int) -> int:
    # C# int division truncates toward zero; Python's // floors.
    # A zero den raises ZeroDivisionError here, as Python does.
    if num == -0x80000000 and den == -1:
        raise OverflowException()
    quotient = abs(num) // abs(den)
    return quotient if (num < 0) == (den < 0) else -quotient


def are_sample_sizes_equal(sm: AwtSampleModel) -> bool:
    all_same_size = True
    sample_size = sm.sample_size
    if len(sample_size) == 0:
        raise IndexOutOfRangeException()
    sample_size0 = sample_size[0]
    num_bands = len(sample_size)

    for i in range(1, num_bands):
        if sample_size[i] != sample_size0:
            all_same_size = False
            break

    return all_same_size


def ceil(num: int, den: int) -> int:
    if num > 0:
        num = _wrap32(num + den - 1)

    return _div32(num, den)


def create_mask(bitsPerSample: list[int], band: int) -> int:
    if not 0 <= band < len(bitsPerSample):
        raise IndexOutOfRangeException()
    mask = _wrap32(_shl32(1, bitsPerSample[band]) - 1)
    for i in range(band + 1, len(bitsPerSample)):
        mask = _shl32(mask, bitsPerSample[i])

    return mask


def floor(num: int, den: int) -> int:
    if num < 0:
        num = _wrap32(num - (den - 1))

    return _div32(num, den)


def get_bits_per_pixel(sm: AwtSampleModel) -> int:
    bits_per_pixel = 0
    sample_size = sm.sample_size
    num_bands = len(sample_size)
    for i in range(num_bands):
        bits_per_pixel += sample_size[i]

    return bits_per_pixel


def get_data_type_from_num_bits(numBits: int, isSigned: bool) -> AwtDataBufferType:
    if numBits <= 8:
        data_type = AwtDataBufferType.Byte

    elif numBits <= 16:
        data_type = AwtDataBufferType.Short if isSigned else AwtDataBufferType.Ushort

    else:
        data_type = AwtDataBufferType.Int

    return data_type


def get_data_type_size(dataType: AwtDataBufferType) -> int:
    data_type_size = 0
    if dataType == AwtDataBufferType.Byte:
        data_type_size = 8
    elif dataType in (AwtDataBufferType.Short, AwtDataBufferType.Ushort):
        data_type_size = 16
    elif dataType in (AwtDataBufferType.Int, AwtDataBufferType.Float):
        data_type_size = 32
    elif dataType == AwtDataBufferType.Double:
        data_type_size = 64
    else:
        raise IOException("Unknown data type " + AwtDataBufferType(dataType).name)

    return data_type_size


def is_binary(sm: AwtSampleModel) -> bool:
    return (
        isinstance(sm, AwtMultiPixelPackedSampleModel)
        and sm.pixel_bit_stride == 1
        and sm.num_bands == 1
        and sm.data_type == AwtDataBufferType.Byte
    )


def is_data_buffer_bit_contiguous(sm: AwtSampleModel) -> bool:
    data_type_size = get_data_type_size(sm.data_type)

    if isinstance(sm, AwtComponentSampleModel):
        num_bands = sm.num_bands
        for i in range(num_bands):
            if sm.get_sample_size(i) != data_type_size:
                # Sample does not fill data element.
                return False

    elif isinstance(sm, AwtMultiPixelPackedSampleModel):
        # A zero remainder is the same in C# and Python.
        if data_type_size % sm.pixel_bit_stride != 0:
            # Pixels do not fill the data element.
            return False

    elif isinstance(sm, AwtSinglePixelPackedSampleModel):
        num_bands = sm.num_bands
        num_bits = 0
        for i in range(num_bands):
            num_bits += sm.get_sample_size(i)
        if num_bits != data_type_size:
            # Pixel does not fill the data element.
            return False

    else:
        # Unknown SampleModel class.
        return False

    return True


def x_to_tile_x(x: int, tileGridXOffset: int, tileWidth: int) -> int:
    x = _wrap32(x - tileGridXOffset)
    if x < 0:
        x = _wrap32(x + (1 - tileWidth))  # force round to -infinity (ceiling)
    return _div32(x, tileWidth)


def y_to_tile_y(y: int, tileGridYOffset: int, tileHeight: int) -> int:
    y = _wrap32(y - tileGridYOffset)
    if y < 0:
        y = _wrap32(y + (1 - tileHeight))  # force round to -infinity (ceiling)
    return _div32(y, tileHeight)