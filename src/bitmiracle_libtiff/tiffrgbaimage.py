from __future__ import annotations

import io
import warnings
from typing import TYPE_CHECKING, Any

import numpy as np
from PIL import Image
from PIL.TiffImagePlugin import ImageFileDirectory_v2

from bitmiracle_libtiff.orientation import Orientation
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from bitmiracle_libtiff.tifferrorhandler import TiffErrorHandler
    from bitmiracle_libtiff.tifftag import TiffTag
else:
    TiffErrorHandler = _lazy_import(globals(), 'TiffErrorHandler', 'bitmiracle_libtiff.tifferrorhandler', 'TiffErrorHandler')
    TiffTag = _lazy_import(globals(), 'TiffTag', 'bitmiracle_libtiff.tifftag', 'TiffTag')

if TYPE_CHECKING:
    from bitmiracle_libtiff.tiff import Tiff

_METHOD = 'TiffRgbaImage'
_CANNOT_HANDLE = 'Sorry, can not handle image'

_MINISWHITE = 0
_SEPARATED = 5
_CIELAB = 8

_PHOTOMETRIC = 262
_ORIENTATION = 274
_WHITEPOINT = 318
_COLORMAP = 320
_EXTRASAMPLES = 338

_INVERSE = {
    2: Image.Transpose.FLIP_LEFT_RIGHT,
    3: Image.Transpose.ROTATE_180,
    4: Image.Transpose.FLIP_TOP_BOTTOM,
    5: Image.Transpose.TRANSPOSE,
    6: Image.Transpose.ROTATE_90,
    7: Image.Transpose.TRANSVERSE,
    8: Image.Transpose.ROTATE_270,
}

# (starts at the bottom, starts at the right) for each of the eight orientations
_CORNER = {
    1: (0, 0), 2: (0, 1), 3: (1, 1), 4: (1, 0),
    5: (0, 0), 6: (0, 1), 7: (1, 1), 8: (1, 0),
}

# What this module needs from a Tiff object beyond its public API: the TiffStream it
# reads through, the client_data given to client_open and the index of the current
# directory. All of the coupling to Tiff internals is in _tiff_source.
_STREAM_ATTRS = ('_stream', '_tiff_stream', '_tiffstream', 'stream')
_CLIENT_DATA_ATTRS = ('_client_data', '_clientdata', 'client_data')
_DIRECTORY_ATTRS = (
    '_current_directory', '_current_dir', '_curdir', '_cur_dir', '_dir_index',
    '_directory_index', '_current_index', '_current', '_directory', '_dir',
)


def _tiff_source(tif: Tiff) -> tuple[Any, Any, int]:
    stream = None
    for name in _STREAM_ATTRS:
        candidate = getattr(tif, name, None)
        if candidate is not None and hasattr(candidate, 'size') and hasattr(candidate, 'read'):
            stream = candidate
            break

    directory = None
    getter = getattr(tif, 'current_directory', None)
    if callable(getter):
        directory = int(getter())
    else:
        for name in _DIRECTORY_ATTRS:
            candidate = getattr(tif, name, None)
            if isinstance(candidate, int) and not isinstance(candidate, bool):
                directory = candidate
                break

    if stream is None or directory is None:
        raise NotImplementedError(
            'Tiff exposes neither its TiffStream nor its current directory index; '
            'tiff.py has to provide them for TiffRgbaImage to read pixels.')

    client_data = None
    for name in _CLIENT_DATA_ATTRS:
        if hasattr(tif, name):
            client_data = getattr(tif, name)
            break
    return stream, client_data, directory


def _field(tif: Tiff, tag: TiffTag, defaulted: bool = False) -> int | None:
    values = tif.get_field_defaulted(tag) if defaulted else tif.get_field(tag)
    if not values:
        return None
    return values[0].to_int()


def _first(value: Any) -> Any:
    if isinstance(value, (tuple, list)):
        return value[0] if value else None
    return value


def _report_error(tif: Tiff, client_data: Any, text: str) -> None:
    from bitmiracle_libtiff.tiff import Tiff as _Tiff

    current = _Tiff.set_error_handler(None)
    _Tiff.set_error_handler(current)
    handler = current if current is not None else TiffErrorHandler()
    handler.error_handler(tif, _METHOD, text, ())
    handler.error_handler_ext(tif, client_data, _METHOD, text, ())


def _read_all(stream: Any, client_data: Any) -> bytes:
    position = stream.seek(client_data, 0, 1)
    remaining = stream.size(client_data)
    stream.seek(client_data, 0, 0)
    chunks = []
    while remaining > 0:
        buffer = bytearray(min(remaining, 1 << 20))
        count = stream.read(client_data, buffer, 0, len(buffer))
        if count <= 0:
            break
        chunks.append(bytes(buffer[:count]))
        remaining -= count
    if isinstance(position, int):
        stream.seek(client_data, position, 0)
    return b''.join(chunks)


def _read_directory(data: bytes, index: int) -> ImageFileDirectory_v2:
    fp = io.BytesIO(data)
    prefix = fp.read(8)
    if 43 in prefix[2:4]:
        prefix += fp.read(8)
    ifd = ImageFileDirectory_v2(prefix)
    offset = ifd.next
    for _ in range(index + 1):
        if not offset:
            raise ValueError(f'Directory {index} is not in the file')
        fp.seek(offset)
        ifd.load(fp)
        offset = ifd.next
    return ifd


def _from_image(image: Image.Image) -> np.ndarray:
    return np.frombuffer(image.tobytes(), dtype=np.uint8).reshape(image.height, image.width, 4)


def _from_bands(image: Image.Image) -> np.ndarray:
    bands = [
        np.frombuffer(band.tobytes(), dtype=np.uint8).reshape(image.height, image.width)
        for band in image.split()
    ]
    return np.stack(bands, axis=-1)


def _white_point(ifd: ImageFileDirectory_v2) -> tuple[Any, Any, Any]:
    f = np.float32
    white = ifd.get(_WHITEPOINT)
    if white is not None and len(white) >= 2:
        x, y = f(float(white[0])), f(float(white[1]))
    else:
        d50 = (f(96.4250), f(100.0), f(82.4680))
        total = d50[0] + d50[1] + d50[2]
        x, y = d50[0] / total, d50[1] / total
    y0 = f(100.0)
    return x / y * y0, y0, (f(1.0) - x - y) / y * y0


def _lab_rgba(lab: np.ndarray, ifd: ImageFileDirectory_v2) -> np.ndarray:
    f = np.float32
    x0, y0, z0 = _white_point(ifd)
    lightness = lab[..., 0].astype(f) * f(100.0) / f(255.0)
    a = (lab[..., 1].astype(np.int16) - 128).astype(f)
    b = (lab[..., 2].astype(np.int16) - 128).astype(f)

    dark = lightness < f(8.856)
    y_dark = (lightness * y0) / f(903.292)
    cby = np.where(dark, f(7.787) * (y_dark / y0) + f(16.0) / f(116.0), (lightness + f(16.0)) / f(116.0))
    y = np.where(dark, y_dark, y0 * cby * cby * cby)
    t = a / f(500.0) + cby
    x = np.where(t < f(0.2069), x0 * (t - f(0.13793)) / f(7.787), x0 * t * t * t)
    t = cby - b / f(200.0)
    z = np.where(t < f(0.2069), z0 * (t - f(0.13793)) / f(7.787), z0 * t * t * t)

    matrix = (
        (f(3.2410), f(-1.5374), f(-0.4986)),
        (f(-0.9692), f(1.8760), f(0.0416)),
        (f(0.0556), f(-0.2040), f(1.0570)),
    )
    step = (f(100.0) - f(1.0)) / f(1500)
    gamma = 1.0 / float(f(2.4))
    table = f(255) * np.power(np.arange(1501, dtype=np.float64) / 1500.0, gamma).astype(f)

    channels = []
    for row in matrix:
        luminance = row[0] * x + row[1] * y + row[2] * z
        luminance = np.minimum(np.maximum(luminance, f(1.0)), f(100.0))
        index = np.minimum(((luminance - f(1.0)) / step).astype(np.int32), 1500)
        value = (table[index].astype(np.float64) + 0.5).astype(np.uint32)
        channels.append(np.minimum(value, 255))
    channels.append(np.full(lightness.shape, 255))
    return np.stack(channels, axis=-1).astype(np.uint8)


def _rgba_array(image: Image.Image, ifd: ImageFileDirectory_v2) -> np.ndarray:
    mode = image.mode
    if mode in ('1', 'L', 'RGB'):
        return _from_image(image.convert('RGBA'))

    if mode.startswith('I;16'):
        values = np.frombuffer(image.convert('I').tobytes(), dtype=np.int32)
        gray = (values.reshape(image.height, image.width) >> 8).astype(np.uint8)
        if _first(ifd.get(_PHOTOMETRIC)) == _MINISWHITE:
            gray = 255 - gray
        rgba = np.empty(gray.shape + (4,), dtype=np.uint8)
        rgba[..., :3] = gray[..., None]
        rgba[..., 3] = 255
        return rgba

    if mode == 'P':
        colormap = ifd.get(_COLORMAP)
        if not colormap:
            raise ValueError('Palette image without a ColorMap field')
        shift = 8 if any(v >= 256 for v in colormap) else 0
        values = [v >> shift for v in colormap]
        count = len(values) // 3
        palette = []
        for i in range(count):
            palette += [values[i], values[count + i], values[2 * count + i]]
        image.putpalette(palette)
        return _from_image(image.convert('RGBA'))

    if mode == 'RGBA':
        if _first(ifd.get(_EXTRASAMPLES)) in (1, 2):
            return _from_image(image.convert('RGBa'))
        return _from_image(image.convert('RGB').convert('RGBA'))

    if mode == 'CMYK':
        cmyk = _from_bands(image).astype(np.uint32)
        inverse_key = 255 - cmyk[..., 3]
        channels = [(inverse_key * (255 - cmyk[..., i])) // 255 for i in range(3)]
        channels.append(np.full(inverse_key.shape, 255))
        return np.stack(channels, axis=-1).astype(np.uint8)

    if mode == 'LAB':
        return _lab_rgba(_from_bands(image), ifd)

    raise ValueError(f'{_CANNOT_HANDLE} (Pillow decoded the page as mode {mode})')


def _decode(data: bytes, directory: int, width: int, height: int) -> np.ndarray:
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        ifd = _read_directory(data, directory)
        with Image.open(io.BytesIO(data)) as page:
            page.seek(directory)
            page.load()
            inverse = _INVERSE.get(_first(ifd.get(_ORIENTATION)) or 1)
            image = page.transpose(inverse) if inverse is not None else page
            if image.size != (width, height):
                raise ValueError(
                    f'Pillow decoded {image.size[0]}x{image.size[1]}, the directory says {width}x{height}')
            return _rgba_array(image, ifd)


def _flips(file_orientation: int, requested: int) -> tuple[bool, bool]:
    current = _CORNER.get(int(file_orientation))
    wanted = _CORNER.get(int(requested))
    if current is None or wanted is None:
        return False, False
    return current[0] != wanted[0], current[1] != wanted[1]


class TiffRgbaImage:
    '''RGBA raster of one TIFF directory, built by the rules of LibTiff.NET.

    Created only by create(); the constructor is not part of the LibTiff.NET surface.
    '''

    def __init__(self, tif: Tiff, stop_on_error: bool, width: int, height: int,
                 orientation: Orientation, source: tuple[Any, Any, int]) -> None:
        self._tif = tif
        self._stop_on_error = stop_on_error
        self._width = width
        self._height = height
        self._orientation = orientation
        self._source = source
        self._req_orientation = Orientation.BOTLEFT

    @staticmethod
    def create(tif: Tiff, stop_on_error: bool) -> tuple[TiffRgbaImage | None, str | None]:
        '''Checks the tags of the current directory; no pixels are decoded.

        Returns (image, None) or (None, message). The message is None on success.
        '''
        ok, message = tif.rgba_image_ok()
        if not ok:
            return None, message

        photometric = _field(tif, TiffTag.PHOTOMETRIC)
        bits = _field(tif, TiffTag.BITSPERSAMPLE, True)
        if photometric in (_SEPARATED, _CIELAB) and bits == 16:
            return None, _CANNOT_HANDLE

        width = _field(tif, TiffTag.IMAGEWIDTH)
        height = _field(tif, TiffTag.IMAGELENGTH)
        if not width or not height:
            return None, 'Missing required ImageWidth or ImageLength field'

        orientation = Orientation(_field(tif, TiffTag.ORIENTATION, True) or 1)
        image = TiffRgbaImage(tif, bool(stop_on_error), width, height, orientation, _tiff_source(tif))
        return image, None

    def get_raster(self, raster: Any, offset: int, width: int, height: int) -> bool:
        '''Writes width x height pixels in place into raster, from element offset.

        A pixel is r | g << 8 | b << 16 | a << 24. A decoding failure is False plus a
        message to the error handler, not an exception.
        '''
        if offset < 0 or width < 0 or height < 0:
            raise ValueError('offset, width and height must not be negative')

        stream, client_data, directory = self._source
        if width > self._width or height > self._height:
            _report_error(self._tif, client_data, 'Raster is larger than the image')
            return False

        data = _read_all(stream, client_data)
        try:
            pixels = _decode(data, directory, self._width, self._height)
        except Exception as error:
            _report_error(self._tif, client_data, str(error) or type(error).__name__)
            return False

        flip_rows, flip_columns = _flips(self._orientation, self._req_orientation)
        block = pixels[:height, :width]
        if flip_rows:
            block = block[::-1]
        if flip_columns:
            block = block[:, ::-1]
        payload = np.ascontiguousarray(block).tobytes()

        view = memoryview(raster).cast('B')
        start = offset * 4
        end = start + len(payload)
        if end > len(view):
            raise ValueError('raster is too small for the requested offset, width and height')
        view[start:end] = payload
        return True

    @property
    def height(self) -> int:
        return self._height

    @property
    def req_orientation(self) -> Orientation:
        return self._req_orientation

    @req_orientation.setter
    def req_orientation(self, value: Orientation | int) -> None:
        self._req_orientation = Orientation(int(value))
