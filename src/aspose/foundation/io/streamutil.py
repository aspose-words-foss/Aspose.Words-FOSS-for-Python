import typing

from aspose.foundation.base import mathutil
from dotnet.encoding import BinaryReader, File, MemoryStream, streams
from dotnet.exceptions import ArgumentNullException, EndOfStreamException
from aspose.foundation import _fast_paths
from aspose.foundation import _fast_io


def copy_file_to_byte_array(fileName: str) -> list[int]:
    with File.open_read(fileName) as stream:
        return copy_stream_to_byte_array(stream)


def copy_stream(srcStream: typing.IO[bytes], dstStream: typing.IO[bytes]) -> None:
    if srcStream is None:
        raise ArgumentNullException("srcStream")
    if dstStream is None:
        raise ArgumentNullException("dstStream")

    buf = [0] * 65536
    while True:
        # Read returns 0 when reached end of stream. Checking for negative too to make it conceptually close to Java.
        bytes_read = streams.read(srcStream, buf, 0, len(buf))
        if bytes_read <= 0:
            break
        else:
            streams.write(dstStream, buf, 0, bytes_read)


def copy_stream_if_not_memory(srcStream: typing.IO[bytes]) -> MemoryStream:
    src_memory_stream = srcStream if isinstance(srcStream, MemoryStream) else None
    if src_memory_stream is not None:
        return src_memory_stream

    length = streams.length(srcStream)
    result = MemoryStream(((length + 2**31) & 0xFFFFFFFF) - 2**31)
    copy_stream(srcStream, result)
    return result


def copy_stream_to_byte_array(srcStream: typing.IO[bytes]) -> list[int]:
    if _fast_paths.ENABLED:
        result = _fast_io.copy_zip_stream_to_byte_array(srcStream)
        if result is not _fast_paths.DECLINED:
            return result
    return _copy_stream_to_byte_array_port(srcStream)

def _copy_stream_to_byte_array_port(srcStream: typing.IO[bytes]) -> list[int]:
    if srcStream is None:
        raise ArgumentNullException("srcStream")

    # RK Casting length to integer to make code autoportable to Java.
    length = streams.length(srcStream)
    result = [0] * (((length + 2**31) & 0xFFFFFFFF) - 2**31)
    with MemoryStream(result) as dst_stream:
        srcStream.seek(0)
        copy_stream(srcStream, dst_stream)
        return result


def has_enough_bytes_to_read(reader: BinaryReader, bytesCount: int) -> bool:
    stream = reader.base_stream
    return bytesCount <= (streams.length(stream) - stream.tell())


def is_ends_with(stream: typing.IO[bytes], bytes: list[int], defaultBufferLength: int = 1024) -> bool:
    if len(bytes) == 0 or streams.length(stream) < len(bytes):
        return False

    # Allocate buffer for reading the stream.
    buffer = [0] * min(defaultBufferLength, len(bytes))

    # Save current stream position.
    position = stream.tell()

    # Move to position from which we should start to read the stream.
    stream.seek(streams.length(stream) - len(bytes))

    # The current position within bytes array.
    bytes_pos = 0

    # Read first portion of stream bytes.
    count = streams.read(stream, buffer, 0, len(buffer))
    while count > 0:
        i = 0
        while i < count:
            if buffer[i] != bytes[bytes_pos]:
                # Restore original stream position before exit.
                stream.seek(position)
                return False

            i += 1
            bytes_pos += 1

        # Read next portion of stream bytes.
        count = streams.read(stream, buffer, 0, len(buffer))

    # Restore original stream position before exit.
    stream.seek(position)
    return True


def read(stream: typing.IO[bytes], buffer: list[int], offset: int, count: int) -> None:
    total_bytes_read = try_read(stream, buffer, offset, count)

    if total_bytes_read != count:
        raise EndOfStreamException(
            "End of stream reached with " + str(count - total_bytes_read) + " bytes left to read")


def read_and_return(stream: typing.IO[bytes], length: int) -> list[int]:
    save_pos = stream.tell()

    remaining = streams.length(stream) - stream.tell()
    if remaining < length:
        length = ((remaining + 2**31) & 0xFFFFFFFF) - 2**31  # read as much as we have

    data = [0] * length
    read(stream, data, 0, len(data))
    stream.seek(save_pos)
    return data


def read_stream(srcStream: typing.IO[bytes], numberOfBytesToRead: int) -> list[int]:
    with MemoryStream() as dst_stream:
        buf = [0] * numberOfBytesToRead
        total_bytes = 0
        while total_bytes < numberOfBytesToRead:
            bytes_read = streams.read(srcStream, buf, 0, len(buf))
            total_bytes += bytes_read
            if bytes_read <= 0:
                break

            dst_stream.write(buf, 0, bytes_read)

        return dst_stream.to_array()


def seek_to_next_page(stream: typing.IO[bytes], pageSize: int) -> None:
    new_pos = mathutil.round_up(stream.tell(), pageSize)

    if streams.length(stream) < new_pos:
        streams.set_length(stream, new_pos)

    stream.seek(new_pos)


def try_read(stream: typing.IO[bytes], buffer: list[int], offset: int, count: int) -> int:
    total_bytes_read = 0

    while total_bytes_read < count:
        bytes_read = streams.read(stream, buffer, offset + total_bytes_read, count - total_bytes_read)
        total_bytes_read += bytes_read

        # We have reached the end of the stream.
        if bytes_read == 0:
            break

    return total_bytes_read


def write_ansi_string_to_stream(value: str, stream: typing.IO[bytes]) -> None:
    # C# walks the UTF-16 code units of value; (byte)c keeps the low eight bits of each.
    for ch in value:
        code = ord(ch)
        if code > 0xFFFF:
            code -= 0x10000
            units = (0xD800 + (code >> 10), 0xDC00 + (code & 0x3FF))
        else:
            units = (code,)
        for unit in units:
            streams.write_byte(stream, unit & 0xFF)