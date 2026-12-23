from __future__ import annotations

import typing
from typing import overload

from aspose.foundation.zip.compressionmode import CompressionMode
from aspose.foundation.zip.deflatestream import DeflateStream
from dotnet.encoding import MemoryStream, streams
from dotnet.exceptions import InvalidOperationException
from aspose.foundation.io.streamutil import copy_stream
from aspose.foundation.zip.zipfile import ZipFile
from aspose.foundation.common.zipmethod import ZipMethod
from aspose.foundation.zip.zlibstream import ZlibStream


def create_inflater_or_deflater_stream(method: ZipMethod, stream: typing.IO[bytes], compressionMode: CompressionMode) -> typing.IO[bytes]:
    if method == ZipMethod.Deflate:
        return DeflateStream(stream, compressionMode, True)
    if method == ZipMethod.Zlib:
        return ZlibStream(stream, compressionMode, True)
    raise InvalidOperationException("Unknown compression method specified.")


@overload
def deflate(srcBytes: list[int], method: ZipMethod, /) -> list[int]: ...
@overload
def deflate(srcStream: typing.IO[bytes], method: ZipMethod, /) -> list[int]: ...
@overload
def deflate(srcStream: typing.IO[bytes], dstStream: typing.IO[bytes], method: ZipMethod, /) -> int: ...
@overload
def deflate(bytes: list[int], offset: int, count: int, dstStream: typing.IO[bytes], method: ZipMethod, /) -> None: ...
def deflate(srcBytes: list[int] | typing.IO[bytes], method: ZipMethod | typing.IO[bytes] | int, count: ZipMethod | int = ..., dstStream: typing.IO[bytes] = ..., method_5: ZipMethod = ..., /) -> list[int] | int | None:
    if method_5 is not ...:
        # Deflate(byte[] bytes, int offset, int count, Stream dstStream, ZipMethod method)
        with create_inflater_or_deflater_stream(method_5, dstStream, CompressionMode.Compress) as deflater_stream:
            streams.write(deflater_stream, srcBytes, method, count)
        return None
    if count is not ...:
        # Deflate(Stream srcStream, Stream dstStream, ZipMethod method) -> int
        src_stream = srcBytes
        dst_stream = method
        start_pos = ((dst_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31
        with create_inflater_or_deflater_stream(count, dst_stream, CompressionMode.Compress) as deflater_stream:
            copy_stream(src_stream, deflater_stream)
        end_pos = ((dst_stream.tell() + 2**31) & 0xFFFFFFFF) - 2**31
        return ((end_pos - start_pos + 2**31) & 0xFFFFFFFF) - 2**31
    if isinstance(srcBytes, (bytes, bytearray, memoryview, list)):
        # Deflate(byte[] srcBytes, ZipMethod method) -> byte[]
        with MemoryStream(srcBytes) as src_stream:
            return deflate(src_stream, method)
    # Deflate(Stream srcStream, ZipMethod method) -> byte[]
    with MemoryStream() as dst_stream:
        deflate(srcBytes, dst_stream, method)
        return dst_stream.to_array()


@overload
def inflate(srcBytes: list[int], uncompressedLength: int, method: ZipMethod, /) -> list[int]: ...
@overload
def inflate(srcStream: typing.IO[bytes], uncompressedLength: int, method: ZipMethod, /) -> list[int]: ...
def inflate(srcBytes: list[int] | typing.IO[bytes], uncompressedLength: int, method: ZipMethod, /) -> list[int]:
    if isinstance(srcBytes, (bytes, bytearray, memoryview, list)):
        # Inflate(byte[] srcBytes, int uncompressedLength, ZipMethod method) -> byte[]
        with MemoryStream(srcBytes) as src_stream:
            return inflate(src_stream, uncompressedLength, method)
    # Inflate(Stream srcStream, int uncompressedLength, ZipMethod method) -> byte[]
    src_stream = srcBytes
    if uncompressedLength == 0:
        uncompressedLength = ((streams.length(src_stream) + 2**31) & 0xFFFFFFFF) - 2**31
    dst_stream = MemoryStream(uncompressedLength)
    with create_inflater_or_deflater_stream(method, src_stream, CompressionMode.Decompress) as inflater_stream:
        copy_stream(inflater_stream, dst_stream)
    return dst_stream.to_array()


def is_zip_file(stream: typing.IO[bytes]) -> bool:
    return ZipFile.is_zip_file(stream, False)