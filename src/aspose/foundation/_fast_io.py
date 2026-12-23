"""Fast paths of the port's byte I/O when a package is opened."""
from __future__ import annotations

import io

from aspose.foundation import _fast_paths

_DECLINED = _fast_paths.DECLINED

_COPY_BUFFER = 65536

_FileStream = None
_MemoryStream = None
_CrcCalculatorStream = None
_DeflateStream = None
_ZipStream = None
_streamio = None
_streams = None
_PKZIP_WEAK = None
_UNSET_LIMIT = None
_DECOMPRESS = None
_deflate_read = None
_zip_read = None
_FILE_TYPES = (io.BufferedReader, io.BufferedRandom)


def _bind() -> None:
    global _FileStream, _MemoryStream, _CrcCalculatorStream, _DeflateStream, _ZipStream, _streamio, _streams
    global _PKZIP_WEAK, _UNSET_LIMIT, _DECOMPRESS, _deflate_read, _zip_read
    from dotnet.encoding import _streamio as streamio, streams
    from dotnet.encoding._filestream import FileStream
    from dotnet.encoding.memorystream import MemoryStream
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.crccalculatorstream import CrcCalculatorStream
    from aspose.foundation.zip.deflatestream import DeflateStream
    from aspose.foundation.zip.enums.encryptionalgorithm import EncryptionAlgorithm
    from aspose.foundation.zip.zipstream import ZipStream
    _streamio, _streams = streamio, streams
    _FileStream, _MemoryStream = FileStream, MemoryStream
    _CrcCalculatorStream, _DeflateStream, _ZipStream = CrcCalculatorStream, DeflateStream, ZipStream
    _PKZIP_WEAK = EncryptionAlgorithm.PkzipWeak
    _UNSET_LIMIT = CrcCalculatorStream._CrcCalculatorStream__unset_length_limit
    _DECOMPRESS = CompressionMode.Decompress
    _deflate_read = DeflateStream.read.__wrapped__
    _zip_read = ZipStream.read.__wrapped__


def read_bytes(s, count: int) -> bytes:
    """What ``_streamio.read(s, count)`` returns, for any stream."""
    if _FileStream is None:
        _bind()
    if type(s) is _FileStream and count >= 0 and not getattr(s, "_Stream__closed", False):
        f = s._file
        if type(f) in _FILE_TYPES and not f.closed and f.readable():
            return s._open().read(count)
    return _streamio.read(s, count)


def get_compressed_bytes(entry):
    """Fast path of ``ZipEntry.get_compressed_bytes``."""
    if _FileStream is None:
        _bind()
    if entry.encryption == _PKZIP_WEAK:
        return _DECLINED
    input_ = entry.archive_stream
    entry._zipfile.seek_from_origin(entry.file_data_position)
    size = entry._CompressedFileDataSize
    if size <= 0:
        return [0] * size
    data = read_bytes(input_, size)
    if len(data) == size:
        entry.check_read(size)
        return list(data)
    buf = bytearray(size)
    offset = 0
    while True:
        n = len(data)
        buf[offset:offset + n] = data
        entry.check_read(n)
        offset += n
        if not size > offset:
            return list(buf)
        data = read_bytes(input_, size - offset)


def read_crc_chunk(crc, buffer, offset: int, count: int):
    """``streams.read(crc, buffer, offset, count)`` for a ``CrcCalculatorStream`` over a stored or deflated part."""
    if _FileStream is None:
        _bind()
    if type(crc) is not _CrcCalculatorStream or getattr(crc, "_Stream__closed", False):
        return _DECLINED
    if crc._CrcCalculatorStream__length_limit != _UNSET_LIMIT:
        return _DECLINED
    if type(buffer) is not list or offset < 0 or count < 0 or count > len(buffer) - offset:
        return _DECLINED
    inner = crc._CrcCalculatorStream__inner_stream
    t = type(inner)
    if t is _MemoryStream:
        if not inner._is_open:
            return _DECLINED
        data = inner.read(count)
    elif t is _DeflateStream:
        if inner._DeflateStream__disposed or getattr(inner, "_Stream__closed", False):
            return _DECLINED
        source = inner._baseStream._stream
        if type(source) is not _MemoryStream or not source._is_open:
            return _DECLINED
        tmp = [0] * count
        n = _deflate_read(inner, tmp, 0, count)
        data = bytes(tmp[:n])
    else:
        return _DECLINED
    n = len(data)
    if n > 0:
        crc._CrcCalculatorStream__crc_32.slurp_block(data, 0, n)
    buffer[offset:offset + n] = data
    return n


def initialize_zip_buffer(zs):
    """Fast path of ``ZipStream.initialize_buffer``."""
    if _FileStream is None:
        _bind()
    if type(zs) is not _ZipStream:
        return _DECLINED
    compressed = zs._ZipStream__compressed_stream
    if type(compressed) is not _MemoryStream or not compressed._is_open:
        return _DECLINED
    zs._ZipStream__position = 0
    zs._ZipStream__buffer_position = 0
    compressed.seek(0)
    size = zs._ZipStream__buffer_size
    if zs._ZipStream__buffer is None:
        zs._ZipStream__buffer = [0] * size
    deflate_stream = (_DeflateStream(compressed, _DECOMPRESS, True) if zs._ZipStream__is_compressed
                      else compressed)
    decompressed = _CrcCalculatorStream(deflate_stream)
    zs._ZipStream__decompressed_stream = decompressed
    buffer = zs._ZipStream__buffer
    n = read_crc_chunk(decompressed, buffer, 0, size)
    if n is _DECLINED:
        n = _streams.read(decompressed, buffer, 0, size)
    zs._ZipStream__chunk_size = n
    return None


def read_next_zip_chunk(zs):
    """Fast path of ``ZipStream.read_next_chunk``."""
    if _FileStream is None:
        _bind()
    if type(zs) is not _ZipStream:
        return _DECLINED
    n = read_crc_chunk(zs._ZipStream__decompressed_stream, zs._ZipStream__buffer, 0, zs._ZipStream__buffer_size)
    if n is _DECLINED:
        return _DECLINED
    zs._ZipStream__buffer_position += zs._ZipStream__chunk_size
    zs._ZipStream__chunk_size = n
    return n


def copy_zip_stream_to_byte_array(src):
    """Fast path of ``streamutil.copy_stream_to_byte_array`` for an open ``ZipStream``."""
    if _FileStream is None:
        _bind()
    if type(src) is not _ZipStream or not src._is_open:
        return _DECLINED
    decompressed = src._ZipStream__decompressed_stream
    if type(decompressed) is not _CrcCalculatorStream:
        return _DECLINED
    if type(decompressed._CrcCalculatorStream__inner_stream) not in (_MemoryStream, _DeflateStream):
        return _DECLINED
    length = src.length
    size = ((length + 2**31) & 0xFFFFFFFF) - 2**31
    result = [0] * size
    with _MemoryStream(result) as dst:
        src.seek(0)
        total = 0
        tmp = None
        while True:
            if total + _COPY_BUFFER <= size:
                n = _zip_read(src, result, total, _COPY_BUFFER)
                if n <= 0:
                    break
                total += n
            else:
                if tmp is None:
                    tmp = [0] * _COPY_BUFFER
                n = _zip_read(src, tmp, 0, _COPY_BUFFER)
                if n <= 0:
                    break
                dst.position = total
                _streams.write(dst, tmp, 0, n)
                total += n
        return result
