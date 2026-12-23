from __future__ import annotations
import datetime
import os
import typing
from enum import IntEnum

from dotnet.encoding import Stream
from aspose.foundation.zip.zlibconstants import Z_BUF_ERROR, Z_OK, Z_STREAM_END, WorkingBufferSizeDefault
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamReader
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidDataException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.crc32 import CRC32
    from aspose.foundation.zip.zlibcodec import ZlibCodec
    from aspose.foundation.zip.zlibexception import ZlibException
    from aspose.foundation.zip.zlibstreamflavor import ZlibStreamFlavor
else:
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidDataException = _lazy_import(globals(), 'InvalidDataException', 'dotnet.exceptions', 'InvalidDataException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    CompressionMode = _lazy_import(globals(), 'CompressionMode', 'aspose.foundation.zip.compressionmode', 'CompressionMode')
    CompressionStrategy = _lazy_import(globals(), 'CompressionStrategy', 'aspose.foundation.zip.compressionstrategy', 'CompressionStrategy')
    FlushType = _lazy_import(globals(), 'FlushType', 'aspose.foundation.zip.flushtype', 'FlushType')
    CRC32 = _lazy_import(globals(), 'CRC32', 'aspose.foundation.zip.crc32', 'CRC32')
    ZlibCodec = _lazy_import(globals(), 'ZlibCodec', 'aspose.foundation.zip.zlibcodec', 'ZlibCodec')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')
    ZlibStreamFlavor = _lazy_import(globals(), 'ZlibStreamFlavor', 'aspose.foundation.zip.zlibstreamflavor', 'ZlibStreamFlavor')


class ZlibBaseStream(Stream):

    class StreamMode(IntEnum):
        Writer = 0
        Reader = 1
        Undefined = 2

        @classmethod
        def _missing_(cls, value):
            if not isinstance(value, int):
                return None
            member = int.__new__(cls, value)
            member._name_ = str(value)
            member._value_ = value
            return member

    def __init__(self, stream: typing.IO[bytes], compressionMode: CompressionMode, level: CompressionLevel, flavor: ZlibStreamFlavor, leaveOpen: bool) -> None:
        self._z = None
        self._streamMode = ZlibBaseStream.StreamMode.Undefined
        self._flushMode = FlushType.None_
        self._flavor = None
        self._compressionMode = None
        self._level = None
        self._leaveOpen = False
        self._workingBuffer = None
        self._bufferSize = WorkingBufferSizeDefault
        self._buf1 = [0]
        self._stream = None
        self.Strategy = CompressionStrategy.Default
        self.__crc = None
        self._GzipFileName = None
        self._GzipComment = None
        self._GzipMtime = datetime.datetime.min
        self._gzipHeaderByteCount = 0
        self.__nomoreinput = False

        self._flushMode = FlushType.None_
        self._stream = stream
        self._leaveOpen = leaveOpen
        self._compressionMode = compressionMode
        self._flavor = flavor
        self._level = level
        # workitem 7159
        if flavor == ZlibStreamFlavor.GZIP:
            self.__crc = CRC32()

    @property
    def can_read(self) -> bool:
        return self._stream.readable()

    @property
    def can_seek(self) -> bool:
        return self._stream.seekable()

    @property
    def can_write(self) -> bool:
        return self._stream.writable()

    def close(self) -> None:
        if self._stream is None:
            return
        try:
            self.finish()
        finally:
            self.end()
            if not self._leaveOpen:
                self._stream.close()
            self._stream = None

    @staticmethod
    def compress_buffer(b: list[int], type: type) -> list[int]:
        # workitem 8460
        ms = MemoryStream()
        compressor = type(ms, CompressionMode.Compress, CompressionLevel.BestCompression)
        with compressor:
            compressor.write(b, 0, len(b))
        return ms.to_array()

    @staticmethod
    def compress_string(s: str, type: type) -> list[int]:
        # workitem 8460
        encoding = Encoding.UTF8
        uncompressed = encoding.get_bytes(s)
        ms = MemoryStream()
        compressor = type(ms, CompressionMode.Compress, CompressionLevel.BestCompression)
        with compressor:
            compressor.write(uncompressed, 0, len(uncompressed))
        return ms.to_array()

    @property
    def crc_32(self) -> int:
        if self.__crc is None:
            return 0
        return self.__crc.crc_32_result

    def flush(self) -> None:
        self._stream.flush()

    @property
    def length(self) -> int:
        return streams.length(self._stream)

    @property
    def position(self) -> int:
        raise NotImplementedException()

    @position.setter
    def position(self, value: int) -> None:
        raise NotImplementedException()

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        # According to MS documentation, any implementation of the IO.Stream.Read function must:
        # (a) throw an exception if offset & count reference an invalid part of the buffer,
        #     or if count < 0, or if buffer is null
        # (b) return 0 only upon EOF, or if count = 0
        # (c) if not EOF, then return at least 1 byte, up to <count> bytes

        if self._streamMode == ZlibBaseStream.StreamMode.Undefined:
            if not self._stream.readable():
                raise ZlibException("The stream is not readable.")
            # for the first read, set up some controls.
            self._streamMode = ZlibBaseStream.StreamMode.Reader
            # (The first reference to _z goes through the private accessor which
            # may initialize it.)
            self.z.available_bytes_in = 0
            if self._flavor == ZlibStreamFlavor.GZIP:
                self._gzipHeaderByteCount = self.read_and_validate_gzip_header()
                # workitem 8501: handle edge case (decompress empty stream)
                if self._gzipHeaderByteCount == 0:
                    return 0

        if self._streamMode != ZlibBaseStream.StreamMode.Reader:
            raise ZlibException("Cannot Read after Writing.")

        if count == 0:
            return 0
        if self.__nomoreinput and self.want_compress:
            return 0  # workitem 8557
        if buffer is None:
            raise ArgumentNullException("buffer")
        if count < 0:
            raise ArgumentOutOfRangeException("count")
        if offset < 0:
            raise ArgumentOutOfRangeException("offset")
        if offset + count > len(buffer):
            raise ArgumentOutOfRangeException("count")

        rc = 0

        # set up the output of the deflate/inflate codec:
        zc = self.z
        zc.output_buffer = buffer
        zc.next_out = offset
        zc.available_bytes_out = count

        # This is necessary in case _workingBuffer has been resized. (new byte[])
        # (The first reference to _workingBuffer goes through the private accessor which
        # may initialize it.)
        zc.input_buffer = self.working_buffer

        while True:
            # need data in _workingBuffer in order to deflate/inflate.  Here, we check if we have any.
            if zc.available_bytes_in == 0 and not self.__nomoreinput:
                # No data available, so try to Read data from the captive stream.
                zc.next_in = 0
                wb = self._workingBuffer
                zc.available_bytes_in = streams.read(self._stream, wb, 0, len(wb))
                if zc.available_bytes_in == 0:
                    self.__nomoreinput = True

            # we have data in InputBuffer; now compress or decompress as appropriate
            if self.want_compress:
                rc = zc.deflate(self._flushMode)
            else:
                rc = zc.inflate(self._flushMode)

            if self.__nomoreinput and rc == Z_BUF_ERROR:
                return 0

            if rc != Z_OK and rc != Z_STREAM_END:
                prefix = "de" if self.want_compress else "in"
                msg = '' if zc.message is None else zc.message
                raise ZlibException(f"{prefix}flating:  rc={rc}  msg={msg}")

            if (self.__nomoreinput or rc == Z_STREAM_END) and zc.available_bytes_out == count:
                break  # nothing more to read

            if not (zc.available_bytes_out > 0 and not self.__nomoreinput and rc == Z_OK):
                break

        # workitem 8557
        # is there more room in output?
        if zc.available_bytes_out > 0:
            if self.__nomoreinput and self.want_compress:
                # no more input data available; therefore we flush to
                # try to complete the read
                rc = zc.deflate(FlushType.Finish)

                if rc != Z_OK and rc != Z_STREAM_END:
                    msg = '' if zc.message is None else zc.message
                    raise ZlibException(f"Deflating:  rc={rc}  msg={msg}")

        rc = count - zc.available_bytes_out

        # calculate CRC after reading
        if self.__crc is not None:
            self.__crc.slurp_block(buffer, offset, rc)

        return rc

    def read_zero_terminated_string(self) -> str:
        from aspose.foundation.zip.gzipstream import GZipStream

        ms = MemoryStream()
        done = False
        while not done:
            # workitem 7740
            n = streams.read(self._stream, self._buf1, 0, 1)
            if n != 1:
                raise ZlibException("Unexpected EOF reading GZIP header.")
            else:
                if self._buf1[0] == 0:
                    done = True
                else:
                    ms.write_byte(self._buf1[0])
        a = ms.to_array()
        return GZipStream.iso8859dash1.get_string(a, 0, len(a))

    def seek(self, offset: int, origin: int) -> int:
        raise NotImplementedException()

    def set_length(self, value: int) -> None:
        streams.set_length(self._stream, value)

    @staticmethod
    def uncompress_buffer(compressed: list[int], type: type) -> list[int]:
        # workitem 8460
        working = [0] * 1024
        output = MemoryStream()
        inp = MemoryStream(compressed)
        decompressor = type(inp, CompressionMode.Decompress)
        with decompressor:
            while True:
                n = decompressor.read(working, 0, len(working))
                if n == 0:
                    break
                output.write(working, 0, n)
        return output.to_array()

    @staticmethod
    def uncompress_string(compressed: list[int], type: type) -> str:
        # workitem 8460
        working = [0] * 1024
        encoding = Encoding.UTF8
        output = MemoryStream()
        inp = MemoryStream(compressed)
        decompressor = type(inp, CompressionMode.Decompress)
        with decompressor:
            while True:
                n = decompressor.read(working, 0, len(working))
                if n == 0:
                    break
                output.write(working, 0, n)

        # reset to allow read from start
        output.seek(0, os.SEEK_SET)
        sr = StreamReader(output, encoding)
        return sr.read_to_end()

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        # workitem 7159
        # calculate the CRC on the unccompressed data  (before writing)
        if self.__crc is not None:
            self.__crc.slurp_block(buffer, offset, count)

        if self._streamMode == ZlibBaseStream.StreamMode.Undefined:
            self._streamMode = ZlibBaseStream.StreamMode.Writer
        elif self._streamMode != ZlibBaseStream.StreamMode.Writer:
            raise ZlibException("Cannot Write after Reading.")

        if count == 0:
            return

        # first reference of z property will initialize the private var _z
        zc = self.z
        zc.input_buffer = buffer
        zc.next_in = offset
        zc.available_bytes_in = count
        done = False
        while not done:
            wb = self.working_buffer
            zc.output_buffer = wb
            zc.next_out = 0
            zc.available_bytes_out = len(wb)
            if self.want_compress:
                rc = zc.deflate(self._flushMode)
            else:
                rc = zc.inflate(self._flushMode)
            if rc != Z_OK and rc != Z_STREAM_END:
                prefix = "de" if self.want_compress else "in"
                msg = '' if zc.message is None else zc.message
                raise ZlibException(prefix + "flating: " + msg)

            streams.write(self._stream, wb, 0, len(wb) - zc.available_bytes_out)

            done = zc.available_bytes_in == 0 and zc.available_bytes_out != 0

            # If GZIP and de-compress, we're done when 8 bytes remain.
            if self._flavor == ZlibStreamFlavor.GZIP and not self.want_compress:
                done = (zc.available_bytes_in == 8 and zc.available_bytes_out != 0)

    def read_and_validate_gzip_header(self) -> int:
        from aspose.foundation.zip.gzipstream import GZipStream

        totalBytesRead = 0
        # read the header on the first read
        header = [0] * 10
        n = streams.read(self._stream, header, 0, len(header))

        # workitem 8501: handle edge case (decompress empty stream)
        if n == 0:
            return 0

        if n != 10:
            raise ZlibException("Not a valid GZIP stream.")

        if header[0] != 0x1F or header[1] != 0x8B or header[2] != 8:
            raise ZlibException("Bad GZIP header.")

        timet = int.from_bytes(bytes(header[4:8]), "little", signed=True)
        self._GzipMtime = GZipStream._unixEpoch + datetime.timedelta(seconds=timet)
        totalBytesRead += n
        if (header[3] & 0x04) == 0x04:
            # read and discard extra field
            n = streams.read(self._stream, header, 0, 2)  # 2-byte length field
            totalBytesRead += n

            extraLength = header[0] + header[1] * 256
            extra = [0] * extraLength
            n = streams.read(self._stream, extra, 0, len(extra))
            if n != extraLength:
                raise ZlibException("Unexpected end-of-file reading GZIP header.")
            totalBytesRead += n
        if (header[3] & 0x08) == 0x08:
            self._GzipFileName = self.read_zero_terminated_string()
        if (header[3] & 0x10) == 0x10:
            self._GzipComment = self.read_zero_terminated_string()
        if (header[3] & 0x02) == 0x02:
            bytesRead = self.read(self._buf1, 0, 1)
            if bytesRead != 1:
                raise InvalidDataException("Failed to read CRC16 byte. Unexpected end of stream.")

        return totalBytesRead

    @property
    def want_compress(self) -> bool:
        return self._compressionMode == CompressionMode.Compress

    def end(self) -> None:
        if self.z is None:
            return
        if self.want_compress:
            self._z.end_deflate()
        else:
            self._z.end_inflate()
        self._z = None

    def finish(self) -> None:
        if self._z is None:
            return

        zc = self._z

        if self._streamMode == ZlibBaseStream.StreamMode.Writer:
            done = False
            while not done:
                wb = self.working_buffer
                zc.output_buffer = wb
                zc.next_out = 0
                zc.available_bytes_out = len(wb)
                if self.want_compress:
                    rc = zc.deflate(FlushType.Finish)
                else:
                    rc = zc.inflate(FlushType.Finish)

                if rc != Z_STREAM_END and rc != Z_OK:
                    prefix = "de" if self.want_compress else "in"
                    msg = '' if zc.message is None else zc.message
                    raise ZlibException(prefix + "flating: " + msg)

                if len(wb) - zc.available_bytes_out > 0:
                    streams.write(self._stream, wb, 0, len(wb) - zc.available_bytes_out)

                done = zc.available_bytes_in == 0 and zc.available_bytes_out != 0
                # If GZIP and de-compress, we're done when 8 bytes remain.
                if self._flavor == ZlibStreamFlavor.GZIP and not self.want_compress:
                    done = (zc.available_bytes_in == 8 and zc.available_bytes_out != 0)

            self.flush()

            # workitem 7159
            if self._flavor == ZlibStreamFlavor.GZIP:
                if self.want_compress:
                    # Emit the GZIP trailer: CRC32 and  size mod 2^32
                    c1 = self.__crc.crc_32_result
                    streams.write(self._stream, list((c1 & 0xFFFFFFFF).to_bytes(4, "little")), 0, 4)
                    c2 = self.__crc.total_bytes_read & 0xFFFFFFFF
                    streams.write(self._stream, list(c2.to_bytes(4, "little")), 0, 4)
                else:
                    raise ZlibException("Writing with decompression is not supported.")

        # workitem 7159
        elif self._streamMode == ZlibBaseStream.StreamMode.Reader and self._flavor == ZlibStreamFlavor.GZIP:
            if not self.want_compress:
                # workitem 8501: handle edge case (decompress empty stream)
                if zc.total_bytes_out == 0:
                    return

                # Read and potentially verify the GZIP trailer: CRC32 and  size mod 2^32
                trailer = [0] * 8

                if zc.available_bytes_in != 8:
                    raise ZlibException(
                        f"Protocol error. mAvailableBytesIn={zc.available_bytes_in}, expected 8")

                trailer[0:8] = list(zc.input_buffer[zc.next_in:zc.next_in + 8])

                crc32_expected = int.from_bytes(bytes(trailer[0:4]), "little", signed=True)
                crc32_actual = self.__crc.crc_32_result
                isize_expected = int.from_bytes(bytes(trailer[4:8]), "little", signed=True)
                isize_actual = int(zc.total_bytes_out & 0xFFFFFFFF)
                if isize_actual >= 0x80000000:
                    isize_actual -= 0x100000000

                if crc32_actual != crc32_expected:
                    actual_hex = format(crc32_actual & 0xFFFFFFFF, '08X')
                    expected_hex = format(crc32_expected & 0xFFFFFFFF, '08X')
                    raise ZlibException(
                        f"Bad CRC32 in GZIP stream. (actual({actual_hex})!=expected({expected_hex}))")

                if isize_actual != isize_expected:
                    raise ZlibException(
                        f"Bad size in GZIP stream. (actual({isize_actual})!=expected({isize_expected}))")

            else:
                # should emit the GZIP trailer here
                raise ZlibException("Reading with compression is not supported.")

    @property
    def working_buffer(self) -> list[int]:
        if self._workingBuffer is None:
            self._workingBuffer = [0] * self._bufferSize
        return self._workingBuffer

    @property
    def z(self) -> ZlibCodec:
        if self._z is None:
            want_rfc1950_header = (self._flavor == ZlibStreamFlavor.ZLIB)
            self._z = ZlibCodec()
            if self._compressionMode == CompressionMode.Decompress:
                self._z.initialize_inflate(want_rfc1950_header)
            else:
                self._z.strategy = self.Strategy
                self._z.initialize_deflate(self._level, want_rfc1950_header)
        return self._z
