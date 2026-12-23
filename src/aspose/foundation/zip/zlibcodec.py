from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import adler
    from aspose.foundation.zip import zlibconstants
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionmode import CompressionMode
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from aspose.foundation.zip.deflatemanager import DeflateManager
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.zlibexception import ZlibException
else:
    adler = _lazy_import(globals(), 'adler', 'aspose.foundation.zip', 'adler')
    zlibconstants = _lazy_import(globals(), 'zlibconstants', 'aspose.foundation.zip', 'zlibconstants')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    CompressionMode = _lazy_import(globals(), 'CompressionMode', 'aspose.foundation.zip.compressionmode', 'CompressionMode')
    CompressionStrategy = _lazy_import(globals(), 'CompressionStrategy', 'aspose.foundation.zip.compressionstrategy', 'CompressionStrategy')
    DeflateManager = _lazy_import(globals(), 'DeflateManager', 'aspose.foundation.zip.deflatemanager', 'DeflateManager')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')


class ZlibCodec:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, mode: CompressionMode, /) -> None: ...
    def __init__(self, mode: CompressionMode = ..., /) -> None:
        self.dstate: DeflateManager = None
        self.istate: "InflateManager" = None
        self._Adler32: int = 0
        self.__input_buffer: list[int] = None
        self.__next_in: int = 0
        self.__available_bytes_in: int = 0
        self.__total_bytes_in: int = 0
        self.__output_buffer: list[int] = None
        self.__next_out: int = 0
        self.__available_bytes_out: int = 0
        self.__total_bytes_out: int = 0
        self.__message: str = None
        self.__compress_level: CompressionLevel = CompressionLevel.Default
        self.__window_bits: int = zlibconstants.WindowBitsDefault
        self.__strategy: CompressionStrategy = CompressionStrategy.Default
        if mode is ...:
            return
        if mode == CompressionMode.Compress:
            rc = self.initialize_deflate()
            if rc != zlibconstants.Z_OK:
                raise ZlibException("Cannot initialize for deflate.")
        elif mode == CompressionMode.Decompress:
            rc = self.initialize_inflate()
            if rc != zlibconstants.Z_OK:
                raise ZlibException("Cannot initialize for inflate.")
        else:
            raise ZlibException("Invalid ZlibStreamFlavor.")

    @property
    def adler_32(self) -> int:
        return self._Adler32

    @property
    def available_bytes_in(self) -> int:
        return self.__available_bytes_in

    @available_bytes_in.setter
    def available_bytes_in(self, value: int) -> None:
        self.__available_bytes_in = value

    @property
    def available_bytes_out(self) -> int:
        return self.__available_bytes_out

    @available_bytes_out.setter
    def available_bytes_out(self, value: int) -> None:
        self.__available_bytes_out = value

    @property
    def compress_level(self) -> CompressionLevel:
        return self.__compress_level

    @compress_level.setter
    def compress_level(self, value: CompressionLevel) -> None:
        self.__compress_level = value

    def deflate(self, flush: FlushType) -> int:
        if self.dstate is None:
            raise ZlibException("No Deflate State!")
        return self.dstate.deflate(flush)

    def end_deflate(self) -> int:
        if self.dstate is None:
            raise ZlibException("No Deflate State!")
        ret = self.dstate.end()
        self.dstate = None
        return ret

    def end_inflate(self) -> int:
        if self.istate is None:
            raise ZlibException("No Inflate State!")
        ret = self.istate.end()
        self.istate = None
        return ret

    def flush_pending(self) -> None:
        dstate = self.dstate
        length = dstate.pendingCount
        if length > self.__available_bytes_out:
            length = self.__available_bytes_out
        if length == 0:
            return
        if (len(dstate.pending) <= dstate.nextPending
                or len(self.__output_buffer) <= self.__next_out
                or len(dstate.pending) < dstate.nextPending + length
                or len(self.__output_buffer) < self.__next_out + length):
            raise ZlibException(
                "Invalid State. (pending.Length={0}, pendingCount={1})".format(
                    len(dstate.pending), dstate.pendingCount))
        self.__output_buffer[self.__next_out:self.__next_out + length] = (
            dstate.pending[dstate.nextPending:dstate.nextPending + length])
        self.__next_out += length
        dstate.nextPending += length
        self.__total_bytes_out += length
        self.__available_bytes_out -= length
        dstate.pendingCount -= length
        if dstate.pendingCount == 0:
            dstate.nextPending = 0

    def inflate(self, flush: FlushType) -> int:
        if self.istate is None:
            raise ZlibException("No Inflate State!")
        return self.istate.inflate(flush)

    @overload
    def initialize_deflate(self) -> int: ...
    @overload
    def initialize_deflate(self, level: CompressionLevel, /) -> int: ...
    @overload
    def initialize_deflate(self, level: CompressionLevel, wantRfc1950Header: bool, /) -> int: ...
    @overload
    def initialize_deflate(self, level: CompressionLevel, bits: int, /) -> int: ...
    @overload
    def initialize_deflate(self, level: CompressionLevel, bits: int, wantRfc1950Header: bool, /) -> int: ...
    def initialize_deflate(self, level: CompressionLevel = ..., wantRfc1950Header: bool | int = ..., wantRfc1950Header_3: bool = ..., /) -> int:
        if level is not ...:
            self.__compress_level = level
        if wantRfc1950Header is ...:
            return self.internal_initialize_deflate(True)
        if isinstance(wantRfc1950Header, bool):
            return self.internal_initialize_deflate(wantRfc1950Header)
        self.__window_bits = wantRfc1950Header
        if wantRfc1950Header_3 is ...:
            return self.internal_initialize_deflate(True)
        return self.internal_initialize_deflate(wantRfc1950Header_3)

    @overload
    def initialize_inflate(self) -> int: ...
    @overload
    def initialize_inflate(self, expectRfc1950Header: bool, /) -> int: ...
    @overload
    def initialize_inflate(self, windowBits: int, /) -> int: ...
    @overload
    def initialize_inflate(self, windowBits: int, expectRfc1950Header: bool, /) -> int: ...
    def initialize_inflate(self, expectRfc1950Header: bool | int = ..., expectRfc1950Header_2: bool = ..., /) -> int:
        from aspose.foundation.zip import _zlib_native
        window_bits = self.__window_bits
        expect = True
        if isinstance(expectRfc1950Header, bool):
            expect = expectRfc1950Header
        elif expectRfc1950Header is not ...:
            window_bits = expectRfc1950Header
            if expectRfc1950Header_2 is not ...:
                expect = expectRfc1950Header_2
        if self.dstate is None:
            try:
                engine = _zlib_native.NativeInflate(self, window_bits, expect)
            except _zlib_native.Unsupported:
                engine = None
            if engine is not None:
                self.__window_bits = window_bits
                self.istate = engine
                return zlibconstants.Z_OK
        return self._initialize_inflate_port(expectRfc1950Header, expectRfc1950Header_2)

    def _initialize_inflate_port(self, expectRfc1950Header: bool | int = ..., expectRfc1950Header_2: bool = ..., /) -> int:
        window_bits = self.__window_bits
        expect = True
        if isinstance(expectRfc1950Header, bool):
            expect = expectRfc1950Header
        elif expectRfc1950Header is not ...:
            window_bits = expectRfc1950Header
            if expectRfc1950Header_2 is not ...:
                expect = expectRfc1950Header_2
        self.__window_bits = window_bits
        if self.dstate is not None:
            raise ZlibException("You may not call InitializeInflate() after calling InitializeDeflate().")
        from aspose.foundation.zip.inflatemanager import InflateManager
        self.istate = InflateManager(expect)
        return self.istate.initialize(self, window_bits)

    @property
    def input_buffer(self) -> list[int]:
        return self.__input_buffer

    @input_buffer.setter
    def input_buffer(self, value: list[int]) -> None:
        self.__input_buffer = value

    def internal_initialize_deflate(self, wantRfc1950Header: bool) -> int:
        from aspose.foundation.zip import _zlib_native
        if self.istate is None:
            try:
                self.dstate = _zlib_native.NativeDeflate(self, self.__compress_level, self.__window_bits, self.__strategy,
                                                         wantRfc1950Header)
                return zlibconstants.Z_OK
            except _zlib_native.Unsupported:
                pass
        return self._internal_initialize_deflate_port(wantRfc1950Header)

    def _internal_initialize_deflate_port(self, wantRfc1950Header: bool) -> int:
        if self.istate is not None:
            raise ZlibException("You may not call InitializeDeflate() after calling InitializeInflate().")
        self.dstate = DeflateManager()
        self.dstate.want_rfc_1950_header_bytes = wantRfc1950Header
        return self.dstate.initialize(self, self.__compress_level, self.__window_bits, self.__strategy)

    @property
    def message(self) -> str:
        return self.__message

    @message.setter
    def message(self, value: str) -> None:
        self.__message = value

    @property
    def next_in(self) -> int:
        return self.__next_in

    @next_in.setter
    def next_in(self, value: int) -> None:
        self.__next_in = value

    @property
    def next_out(self) -> int:
        return self.__next_out

    @next_out.setter
    def next_out(self, value: int) -> None:
        self.__next_out = value

    @property
    def output_buffer(self) -> list[int]:
        return self.__output_buffer

    @output_buffer.setter
    def output_buffer(self, value: list[int]) -> None:
        self.__output_buffer = value

    def read_buffer(self, buf: list[int], start: int, size: int) -> int:
        length = self.__available_bytes_in
        if length > size:
            length = size
        if length == 0:
            return 0
        self.__available_bytes_in -= length
        if self.dstate.want_rfc_1950_header_bytes:
            self._Adler32 = adler.adler_32(self._Adler32, self.__input_buffer, self.__next_in, length)
        buf[start:start + length] = self.__input_buffer[self.__next_in:self.__next_in + length]
        self.__next_in += length
        self.__total_bytes_in += length
        return length

    def reset_deflate(self) -> None:
        if self.dstate is None:
            raise ZlibException("No Deflate State!")
        self.dstate.reset()

    def set_deflate_params(self, level: CompressionLevel, strategy: CompressionStrategy) -> int:
        if self.dstate is None:
            raise ZlibException("No Deflate State!")
        return self.dstate.set_params(level, strategy)

    def set_dictionary(self, dictionary: list[int]) -> int:
        if self.istate is not None:
            return self.istate.set_dictionary(dictionary)
        if self.dstate is not None:
            return self.dstate.set_dictionary(dictionary)
        raise ZlibException("No Inflate or Deflate state!")

    @property
    def strategy(self) -> CompressionStrategy:
        return self.__strategy

    @strategy.setter
    def strategy(self, value: CompressionStrategy) -> None:
        self.__strategy = value

    def sync_inflate(self) -> int:
        if self.istate is None:
            raise ZlibException("No Inflate State!")
        return self.istate.sync()

    @property
    def total_bytes_in(self) -> int:
        return self.__total_bytes_in

    @total_bytes_in.setter
    def total_bytes_in(self, value: int) -> None:
        self.__total_bytes_in = value

    @property
    def total_bytes_out(self) -> int:
        return self.__total_bytes_out

    @total_bytes_out.setter
    def total_bytes_out(self, value: int) -> None:
        self.__total_bytes_out = value

    @property
    def window_bits(self) -> int:
        return self.__window_bits

    @window_bits.setter
    def window_bits(self, value: int) -> None:
        self.__window_bits = value