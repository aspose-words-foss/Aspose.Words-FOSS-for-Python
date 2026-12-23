from __future__ import annotations

import io
import struct
import warnings
from typing import Any

from PIL import Image
from PIL.TiffImagePlugin import AppendingTiffWriter, ImageFileDirectory_v2

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from bitmiracle_libtiff.fieldvalue import FieldValue
    from bitmiracle_libtiff.tifferrorhandler import TiffErrorHandler
    from bitmiracle_libtiff.tiffstream import TiffStream
else:
    FieldValue = _lazy_import(globals(), 'FieldValue', 'bitmiracle_libtiff.fieldvalue', 'FieldValue')
    TiffErrorHandler = _lazy_import(globals(), 'TiffErrorHandler', 'bitmiracle_libtiff.tifferrorhandler', 'TiffErrorHandler')

__all__ = ['Tiff']

__doc__ = '''BitMiracle.LibTiff.Classic.Tiff on top of Pillow.

The public surface is LibTiff.NET's; Pillow objects never leave this module.
Directories and tags are read with ImageFileDirectory_v2 (no Image.open), pages
are written through AppendingTiffWriter over a private adapter that calls the
TiffStream methods positionally.

Hooks for TiffRgbaImage (same package, not part of the LibTiff.NET surface):
  _tags(index=None)   raw tags of a directory as {tag number: Pillow value}
  _stream_adapter()   fresh io.RawIOBase over the TiffStream
  _data               whole file as bytes (files opened for reading)
  _current            index of the current directory
  _report_error(method, text), _report_warning(method, text)
'''

_WIDTH = 256
_LENGTH = 257
_BITS = 258
_COMPRESSION = 259
_PHOTOMETRIC = 262
_ORIENTATION = 274
_SAMPLES = 277
_XRES = 282
_YRES = 283
_PLANAR = 284
_GROUP3 = 292
_GROUP4 = 293
_INKSET = 332
_EXTRA = 338

_RATIONAL_TAGS = (_XRES, _YRES)
_SUPPORTED = frozenset((_WIDTH, _LENGTH, _BITS, _COMPRESSION, _PHOTOMETRIC, _ORIENTATION, _SAMPLES,
                        _XRES, _YRES, _PLANAR, _GROUP3, _GROUP4, _EXTRA))
_DEFAULTS = {_BITS: 1, _COMPRESSION: 1, _ORIENTATION: 1, _SAMPLES: 1, _PLANAR: 1}


def _first(value):
    if isinstance(value, (tuple, list)):
        return value[0] if value else None
    return value


def _as_tuple(value):
    if value is None:
        return ()
    if isinstance(value, (tuple, list, bytes, bytearray)):
        return tuple(value)
    return (value,)


def _int_or(value, default=None):
    value = _first(value)
    try:
        return default if value is None else int(value)
    except (TypeError, ValueError, OverflowError):
        return default


def _convert(number, raw):
    raw = _first(raw)
    if raw is None:
        return None
    try:
        return float(raw) if number in _RATIONAL_TAGS else int(raw)
    except (TypeError, ValueError, OverflowError):
        return None


def _extra_types(tags):
    try:
        return tuple(int(item) for item in _as_tuple(tags.get(_EXTRA)))
    except (TypeError, ValueError):
        return ()


class _StreamAdapter(io.RawIOBase):
    def __init__(self, stream, client_data):
        super().__init__()
        self._stream = stream
        self._client_data = client_data

    def readable(self):
        return True

    def writable(self):
        return True

    def seekable(self):
        return True

    def readinto(self, buffer):
        view = memoryview(buffer).cast('B')
        chunk = bytearray(len(view))
        count = int(self._stream.read(self._client_data, chunk, 0, len(chunk)) or 0)
        view[:count] = chunk[:count]
        return count

    def write(self, data):
        payload = bytes(data)
        self._stream.write(self._client_data, payload, 0, len(payload))
        return len(payload)

    def seek(self, offset, whence=io.SEEK_SET):
        return int(self._stream.seek(self._client_data, offset, whence))

    def tell(self):
        return int(self._stream.seek(self._client_data, 0, io.SEEK_CUR))


class Tiff:
    _error_handler = None

    def __init__(self, name, mode, client_data, stream):
        self._name = name
        self._mode = mode
        self._client_data = client_data
        self._stream = stream
        self._writing = False
        self._disposed = False
        self._data = b''
        self._directories = []
        self._current = 0
        self._page_tags = {}
        self._buffer = None
        self._row_bytes = 0
        self._kind = ''
        self._dirty = False
        self._sealed = False
        self._pages_written = 0
        self._writer = None
        self._rows = {}

    @staticmethod
    def client_open(name, mode, client_data, stream: TiffStream) -> Tiff | None:
        '''Opens a TIFF for reading (r) or writing (w); None if the data is not a TIFF.

        The handler is told why, with the half-built object as tif.'''
        if stream is None:
            raise ValueError('stream must not be None')
        tif = Tiff(name, mode, client_data, stream)
        return tif if tif._open() else None

    @staticmethod
    def set_error_handler(error_handler):
        previous = Tiff._error_handler
        Tiff._error_handler = error_handler
        return previous

    def number_of_directories(self) -> int:
        self._check()
        return self._pages_written if self._writing else len(self._directories)

    def set_directory(self, number) -> bool:
        self._check()
        if self._writing:
            return False
        index = int(number)
        if 0 <= index < len(self._directories):
            self._current = index
            return True
        return False

    def create_directory(self) -> None:
        self._check()
        if not self._writing:
            raise NotImplementedError('create_directory on a file opened for reading: the parsed directories are read-only')
        self._page_tags = {}
        self._buffer = None
        self._dirty = False
        self._sealed = False

    def write_directory(self) -> bool:
        self._check()
        if self._writing:
            self._flush_page()
        return True

    def set_field(self, tag, *value) -> bool:
        self._check()
        number = self._tag_number(tag)
        if not self._writing:
            raise NotImplementedError('set_field on a file opened for reading: the parsed directories are read-only')
        if number == _EXTRA:
            if len(value) != 2:
                raise ValueError('EXTRASAMPLES takes a count and an array of types')
            types = tuple(int(item) for item in _as_tuple(value[1]))
            self._page_tags[number] = types[:int(value[0])]
        else:
            if len(value) != 1:
                raise ValueError(f'tag {number} takes exactly one value')
            self._page_tags[number] = float(value[0]) if number in _RATIONAL_TAGS else int(value[0])
        return True

    def get_field(self, tag):
        '''One FieldValue per element of the tag value, None if the directory lacks the tag.'''
        return self._field(tag, False)

    def get_field_defaulted(self, tag):
        '''Like get_field, but a missing tag with a default gives the default.

        EXTRASAMPLES is [count, types] and [0, None] when there are none.'''
        return self._field(tag, True)

    def write_scanline(self, buffer, offset, row, plane) -> bool:
        '''Copies one row from buffer[offset:] into the page; the caller buffer is not changed.

        plane is ignored: only contiguous pages are written.'''
        self._check()
        if not self._writing:
            return self._fail('File not open for writing')
        if self._sealed:
            return self._fail('The directory has already been written')
        tags = self._page_tags
        width = _int_or(tags.get(_WIDTH))
        height = _int_or(tags.get(_LENGTH))
        if not width:
            return self._fail('Must set ImageWidth before writing data')
        if not height:
            return self._fail('Must set ImageLength before writing data')
        if self._buffer is None:
            self._kind = self._check_supported()
            bits = _int_or(tags.get(_BITS), 1)
            samples = _int_or(tags.get(_SAMPLES), 1)
            self._row_bytes = (width * bits * samples + 7) // 8
            self._buffer = bytearray(self._row_bytes * height)
        if not 0 <= row < height:
            return self._fail(f'{row}: Row out of range, max {height}')
        view = memoryview(buffer)
        if view.format != 'B' or view.ndim != 1:
            view = view.cast('B')
        chunk = view[offset:offset + self._row_bytes]
        if offset < 0 or len(chunk) < self._row_bytes:
            return self._fail(f'Buffer holds fewer than {self._row_bytes} bytes at offset {offset}')
        start = row * self._row_bytes
        self._buffer[start:start + self._row_bytes] = chunk
        self._dirty = True
        return True

    def read_scanline(self, buffer, row, plane=0) -> bool:
        self._check()
        if self._writing:
            return self._fail('File not open for reading')
        size = self.scanline_size()
        data = self._decoded_rows()
        if data is None or not size:
            return self._fail('Cannot decode the image data of the directory')
        height = len(data) // size
        if not 0 <= int(row) < height:
            return self._fail(f'{row}: Row out of range, max {height}')
        start = int(row) * size
        chunk = data[start:start + size]
        if len(buffer) < size:
            return self._fail(f'Buffer holds fewer than {size} bytes')
        if isinstance(buffer, list):
            buffer[0:size] = list(chunk)
        else:
            view = memoryview(buffer)
            if view.format != 'B' or view.ndim != 1:
                view = view.cast('B')
            view[0:size] = chunk
        return True

    def _decoded_rows(self):
        index = self._current
        if index not in self._rows:
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore')
                    image = Image.open(io.BytesIO(self._data))
                    image.seek(index)
                    if image.mode == 'RGB' and image.tile and image.tile[0].args[0] == 'RGBX':
                        image._mode = 'RGBA'
                        image.tile = [t._replace(args=('RGBA',) + tuple(t.args[1:])) for t in image.tile]
                    image.load()
                    if image.mode == '1':
                        photometric = _int_or(self._tags().get(_PHOTOMETRIC))
                        raw = image.tobytes('raw', '1;I' if photometric == 0 else '1')
                    else:
                        raw = image.tobytes()
            except Exception:
                raw = None
            self._rows[index] = raw
        return self._rows[index]

    def rgba_image_ok(self):
        '''Checks the current directory by libtiff rules: (True, None) or (False, message).

        The message is None on success, never an empty string.'''
        self._check()
        tags = self._tags()
        bits = _int_or(tags.get(_BITS), 1)
        if bits not in (1, 2, 4, 8, 16):
            return False, f'Sorry, can not handle images with {bits}-bit samples'
        samples = _int_or(tags.get(_SAMPLES), 1)
        planar = _int_or(tags.get(_PLANAR), 1)
        channels = samples - len(_extra_types(tags))
        photometric = _int_or(tags.get(_PHOTOMETRIC))
        if photometric is None:
            if channels == 1:
                photometric = 1
            elif channels == 3:
                photometric = 2
            else:
                return False, 'Missing needed PhotometricInterpretation tag'
        if photometric in (0, 1, 3):
            if planar == 1 and samples != 1 and bits < 8:
                return False, (f'Sorry, can not handle contiguous data with PhotometricInterpretation={photometric}, '
                               f'and Samples/pixel={samples} and Bits/Sample={bits}')
        elif photometric == 2:
            if channels < 3:
                return False, f'Sorry, can not handle RGB image with Color channels={channels}'
        elif photometric == 5:
            inkset = _int_or(tags.get(_INKSET), 1)
            if inkset != 1:
                return False, f'Sorry, can not handle separated image with InkSet={inkset}'
            if samples < 4:
                return False, f'Sorry, can not handle separated image with Samples/pixel={samples}'
        elif photometric not in (6, 8):
            return False, f'Sorry, can not handle image with PhotometricInterpretation={photometric}'
        return True, None

    def scanline_size(self) -> int:
        self._check()
        tags = self._tags()
        values = []
        for number, default in ((_WIDTH, 0), (_BITS, 1), (_SAMPLES, 1), (_PLANAR, 1)):
            value = tags.get(number)
            if isinstance(value, (tuple, list)):
                value = value[0] if value else None
            values.append(default if value is None else int(value))
        width, bits, samples, planar = values
        if planar == 2:
            samples = 1
        return (width * bits * samples + 7) // 8

    def dispose(self) -> None:
        '''Completes the file (the last page is written here), then closes the stream once.'''
        if self._disposed:
            return
        self._disposed = True
        try:
            if self._writing:
                self._flush_page()
        finally:
            self._stream.close(self._client_data)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.dispose()
        return False

    def _check(self):
        if self._disposed:
            raise ValueError('The Tiff object is disposed')

    def _open(self):
        mode = str(self._mode)
        if not mode or mode[0] not in 'rw' or '+' in mode:
            raise NotImplementedError(
                f'Tiff mode {mode!r} is not wrapped: only r and w; '
                'append and update would need libtiff in-place directory rewriting')
        self._writing = mode[0] == 'w'
        return True if self._writing else self._read_file()

    def _read_file(self):
        adapter = self._stream_adapter()
        adapter.seek(0)
        data = adapter.readall()
        self._data = data
        if len(data) < 8:
            return self._fail('Cannot read TIFF header')
        order = data[:2]
        if order not in (b'II', b'MM'):
            magic = data[0] | data[1] << 8
            return self._fail(f'Not a TIFF or MDI file, bad magic number {magic} (0x{magic:x})')
        endian = '<' if order == b'II' else '>'
        version = struct.unpack(endian + 'H', data[2:4])[0]
        if version != 42:
            return self._fail(f'Not a TIFF file, bad version number {version} (0x{version:x})')
        self._directories = self._load_directories(data, endian)
        if not self._directories:
            return self._fail('Cannot read TIFF directory')
        return True

    @staticmethod
    def _load_directories(data, endian):
        header = data[:8]
        offset = struct.unpack(endian + 'L', data[4:8])[0]
        source = io.BytesIO(data)
        seen = set()
        result = []
        while offset and offset not in seen and offset < len(data):
            seen.add(offset)
            try:
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore')
                    ifd = ImageFileDirectory_v2(header)
                    source.seek(offset)
                    ifd.load(source)
                    tags = {}
                    for tag in list(ifd):
                        try:
                            tags[tag] = ifd[tag]
                        except Exception:
                            continue
            except Exception:
                break
            result.append(tags)
            offset = ifd.next or 0
        return result

    def _stream_adapter(self):
        return _StreamAdapter(self._stream, self._client_data)

    def _tags(self, index=None) -> dict[int, Any]:
        if self._writing:
            return self._page_tags
        return self._directories[self._current if index is None else index]

    @staticmethod
    def _tag_number(tag):
        number = int(tag)
        if number not in _SUPPORTED:
            raise NotImplementedError(f'TIFF tag {number} is not wrapped: only the 13 tags of TiffTag are')
        return number

    def _field(self, tag, defaulted):
        self._check()
        number = self._tag_number(tag)
        tags = self._tags()
        if number == _EXTRA:
            types = _extra_types(tags)
            if types:
                return [FieldValue(len(types)), FieldValue(types)]
            return [FieldValue(0), FieldValue(None)] if defaulted else None
        value = _convert(number, tags.get(number))
        if value is None and defaulted and number in _DEFAULTS:
            value = _DEFAULTS[number]
        return None if value is None else [FieldValue(value)]

    def _report(self, warning, method, text):
        handler = Tiff._error_handler if Tiff._error_handler is not None else TiffErrorHandler()
        if warning:
            handler.warning_handler(self, method, text, ())
            handler.warning_handler_ext(self, self._client_data, method, text, ())
        else:
            handler.error_handler(self, method, text, ())
            handler.error_handler_ext(self, self._client_data, method, text, ())

    def _report_error(self, method, text):
        self._report(False, method, text)

    def _report_warning(self, method, text):
        self._report(True, method, text)

    def _fail(self, text):
        self._report_error(self._name, text)
        return False

    def _check_supported(self):
        tags = self._page_tags
        photometric = _int_or(tags.get(_PHOTOMETRIC))
        compression = _int_or(tags.get(_COMPRESSION), 1)
        bits = _int_or(tags.get(_BITS), 1)
        samples = _int_or(tags.get(_SAMPLES), 1)
        planar = _int_or(tags.get(_PLANAR), 1)
        if planar == 1 and photometric == 2 and bits == 8 and samples == 4 and compression in (1, 5):
            return 'rgba'
        if planar == 1 and photometric == 0 and bits == 1 and samples == 1 and compression in (2, 3, 4):
            return 'bilevel'
        raise NotImplementedError(
            f'Writing a page with photometric={photometric}, compression={compression}, bits={bits}, '
            f'samples={samples}, planar={planar} is not wrapped: only RGBA 8-bit uncompressed or LZW '
            'and 1-bit MINISWHITE CCITT RLE, G3 or G4 are')

    def _compose_page(self):
        tags = self._page_tags
        width = int(tags[_WIDTH])
        height = int(tags[_LENGTH])
        compression = int(tags.get(_COMPRESSION, 1))
        data = bytes(self._buffer)
        options = {}
        if self._kind == 'rgba':
            image = Image.frombytes('RGBX', (width, height), data)
            options['compression'] = 'tiff_lzw' if compression == 5 else 'raw'
        else:
            image = Image.frombytes('1', (width, height), data, 'raw', '1;I')
            name, option_tag = {2: ('tiff_ccitt', None), 3: ('group3', _GROUP3), 4: ('group4', _GROUP4)}[compression]
            options['compression'] = name
            options['tiffinfo'] = {_PHOTOMETRIC: 0, _SAMPLES: 1}
            if option_tag in tags:
                options['tiffinfo'][option_tag] = int(tags[option_tag])
        x, y = tags.get(_XRES), tags.get(_YRES)
        if x is not None or y is not None:
            options['dpi'] = (float(y if x is None else x), float(x if y is None else y))
        return image, options

    def _flush_page(self):
        if not self._dirty or self._sealed:
            return
        image, options = self._compose_page()
        with warnings.catch_warnings():
            warnings.simplefilter('ignore')
            if self._writer is None:
                self._writer = AppendingTiffWriter(self._stream_adapter())
            image.save(self._writer, format='TIFF', **options)
            self._writer.newFrame()
        self._pages_written += 1
        self._sealed = True
        self._dirty = False
