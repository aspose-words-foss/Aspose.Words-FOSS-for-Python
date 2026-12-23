# inflatemanager_mod.py
from __future__ import annotations

from typing import overload

from aspose.foundation.zip.zlibconstants import Z_BUF_ERROR, Z_DATA_ERROR, Z_NEED_DICT, Z_OK, Z_STREAM_END, Z_STREAM_ERROR
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import adler
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.inflateblocks import InflateBlocks
    from aspose.foundation.zip.zlibcodec import ZlibCodec
    from aspose.foundation.zip.zlibexception import ZlibException
else:
    adler = _lazy_import(globals(), 'adler', 'aspose.foundation.zip', 'adler')
    FlushType = _lazy_import(globals(), 'FlushType', 'aspose.foundation.zip.flushtype', 'FlushType')
    InflateBlocks = _lazy_import(globals(), 'InflateBlocks', 'aspose.foundation.zip.inflateblocks', 'InflateBlocks')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')


def _int32(x: int) -> int:
    return ((x + 2**31) & 0xFFFFFFFF) - 2**31


class InflateManager:
    __PRESET_DICT: int = 0x20
    __Z_DEFLATED: int = 8
    __METHOD: int = 0  # waiting for method byte
    __FLAG: int = 1  # waiting for flag byte
    __DICT4: int = 2  # four dictionary check bytes to go
    __DICT3: int = 3  # three dictionary check bytes to go
    __DICT2: int = 4  # two dictionary check bytes to go
    __DICT1: int = 5  # one dictionary check byte to go
    __DICT0: int = 6  # waiting for inflateSetDictionary
    __BLOCKS: int = 7  # decompressing blocks
    __CHECK4: int = 8  # four check bytes to go
    __CHECK3: int = 9  # three check bytes to go
    __CHECK2: int = 10  # two check bytes to go
    __CHECK1: int = 11  # one check byte to go
    __DONE: int = 12  # finished check, done
    __BAD: int = 13  # got an error--stay here
    __mark: list[int] = [0, 0, 0xFF, 0xFF]

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, expectRfc1950HeaderBytes: bool, /) -> None: ...
    def __init__(self, expectRfc1950HeaderBytes: bool = ..., /) -> None:
        self.__handle_rfc_1950_header_bytes: bool = True
        self.mode: int = 0
        self._codec: ZlibCodec = None
        self.method: int = 0
        self.was: list[int] = [0]
        self.need: int = 0
        self.marker: int = 0
        self.wbits: int = 0
        self.blocks: InflateBlocks = None
        if expectRfc1950HeaderBytes is not ...:
            self.__handle_rfc_1950_header_bytes = expectRfc1950HeaderBytes

    def end(self) -> int:
        if self.blocks is not None:
            self.blocks.free()
        self.blocks = None
        return Z_OK

    @property
    def handle_rfc_1950_header_bytes(self) -> bool:
        return self.__handle_rfc_1950_header_bytes

    @handle_rfc_1950_header_bytes.setter
    def handle_rfc_1950_header_bytes(self, value: bool) -> None:
        self.__handle_rfc_1950_header_bytes = value

    def inflate(self, flush: FlushType) -> int:
        f = int(flush)

        if self._codec.input_buffer is None:
            raise ZlibException("InputBuffer is null. ")

        f = Z_BUF_ERROR if f == int(FlushType.Finish) else Z_OK
        r = Z_BUF_ERROR
        while True:
            if self.mode == self.__METHOD:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1

                self.method = self._codec.input_buffer[self._codec.next_in]
                self._codec.next_in += 1
                if (self.method & 0xF) != self.__Z_DEFLATED:
                    self.mode = self.__BAD
                    self._codec.message = f"unknown compression method (0x{self.method:02X})"
                    self.marker = 5  # can't try inflateSync
                    continue
                if (self.method >> 4) + 8 > self.wbits:
                    self.mode = self.__BAD
                    self._codec.message = f"invalid window size ({(self.method >> 4) + 8})"
                    self.marker = 5  # can't try inflateSync
                    continue
                self.mode = self.__FLAG

            if self.mode == self.__FLAG:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                b = self._codec.input_buffer[self._codec.next_in] & 0xFF
                self._codec.next_in += 1

                if (((self.method << 8) + b) % 31) != 0:
                    self.mode = self.__BAD
                    self._codec.message = "incorrect header check"
                    self.marker = 5  # can't try inflateSync
                    continue

                if (b & self.__PRESET_DICT) == 0:
                    self.mode = self.__BLOCKS
                    continue
                self.mode = self.__DICT4

            if self.mode == self.__DICT4:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need = ((self._codec.input_buffer[self._codec.next_in] & 0xFF) << 24) & -16777216
                self._codec.next_in += 1
                self.mode = self.__DICT3

            if self.mode == self.__DICT3:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need += ((self._codec.input_buffer[self._codec.next_in] & 0xFF) << 16) & 0xFF0000
                self._codec.next_in += 1
                self.mode = self.__DICT2

            if self.mode == self.__DICT2:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need += ((self._codec.input_buffer[self._codec.next_in] & 0xFF) << 8) & 0xFF00
                self._codec.next_in += 1
                self.mode = self.__DICT1

            if self.mode == self.__DICT1:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need += self._codec.input_buffer[self._codec.next_in] & 0xFF
                self._codec.next_in += 1
                self._codec._Adler32 = self.need
                self.mode = self.__DICT0
                return Z_NEED_DICT

            if self.mode == self.__DICT0:
                self.mode = self.__BAD
                self._codec.message = "need dictionary"
                self.marker = 0  # can try inflateSync
                return Z_STREAM_ERROR

            if self.mode == self.__BLOCKS:
                r = self.blocks.process(r)
                if r == Z_DATA_ERROR:
                    self.mode = self.__BAD
                    self.marker = 0  # can try inflateSync
                    continue
                if r == Z_OK:
                    r = f

                if r != Z_STREAM_END:
                    return r

                r = f
                self.blocks.reset(self.was)
                if not self.handle_rfc_1950_header_bytes:
                    self.mode = self.__DONE
                    continue
                self.mode = self.__CHECK4

            if self.mode == self.__CHECK4:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need = ((self._codec.input_buffer[self._codec.next_in] & 0xFF) << 24) & -16777216
                self._codec.next_in += 1
                self.mode = self.__CHECK3

            if self.mode == self.__CHECK3:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need += ((self._codec.input_buffer[self._codec.next_in] & 0xFF) << 16) & 0xFF0000
                self._codec.next_in += 1
                self.mode = self.__CHECK2

            if self.mode == self.__CHECK2:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need += ((self._codec.input_buffer[self._codec.next_in] & 0xFF) << 8) & 0xFF00
                self._codec.next_in += 1
                self.mode = self.__CHECK1

            if self.mode == self.__CHECK1:
                if self._codec.available_bytes_in == 0:
                    return r

                r = f

                self._codec.available_bytes_in -= 1
                self._codec.total_bytes_in += 1
                self.need += self._codec.input_buffer[self._codec.next_in] & 0xFF
                self._codec.next_in += 1
                if _int32(self.was[0]) != _int32(self.need):
                    self.mode = self.__BAD
                    self._codec.message = "incorrect data check"
                    self.marker = 5  # can't try inflateSync
                    continue
                self.mode = self.__DONE

            if self.mode == self.__DONE:
                return Z_STREAM_END

            if self.mode == self.__BAD:
                msg = self._codec.message
                raise ZlibException(f"Bad state ({'' if msg is None else msg})")

            raise ZlibException("Stream error.")

    def initialize(self, codec: ZlibCodec, w: int) -> int:
        self._codec = codec
        self._codec.message = None
        self.blocks = None

        # set window size
        if w < 8 or w > 15:
            self.end()
            raise ZlibException("Bad window size.")
        self.wbits = w

        self.blocks = InflateBlocks(
            codec,
            self if self.handle_rfc_1950_header_bytes else None,
            1 << w,
        )

        # reset state
        self.reset()
        return Z_OK

    def reset(self) -> int:
        self._codec.total_bytes_in = 0
        self._codec.total_bytes_out = 0
        self._codec.message = None
        self.mode = self.__METHOD if self.handle_rfc_1950_header_bytes else self.__BLOCKS
        self.blocks.reset(None)
        return Z_OK

    def set_dictionary(self, dictionary: list[int]) -> int:
        index = 0
        length = len(dictionary)
        if self.mode != self.__DICT0:
            raise ZlibException("Stream error.")

        if adler.adler_32(1, dictionary, 0, len(dictionary)) != self._codec._Adler32:
            return Z_DATA_ERROR

        self._codec._Adler32 = adler.adler_32(0, [], 0, 0)

        if length >= (1 << self.wbits):
            length = (1 << self.wbits) - 1
            index = len(dictionary) - length
        self.blocks.set_dictionary(dictionary, index, length)
        self.mode = self.__BLOCKS
        return Z_OK

    def sync(self) -> int:
        # set up
        if self.mode != self.__BAD:
            self.mode = self.__BAD
            self.marker = 0
        n = self._codec.available_bytes_in  # number of bytes to look at
        if n == 0:
            return Z_BUF_ERROR
        p = self._codec.next_in  # pointer to bytes
        m = self.marker  # number of marker bytes found in a row

        # search
        while n != 0 and m < 4:
            if self._codec.input_buffer[p] == self.__mark[m]:
                m += 1
            elif self._codec.input_buffer[p] != 0:
                m = 0
            else:
                m = 4 - m
            p += 1
            n -= 1

        # restore
        delta = p - self._codec.next_in
        self._codec.total_bytes_in += delta
        self._codec.next_in = p
        self._codec.available_bytes_in = n
        self.marker = m

        # return no joy or set up to restart on a new block
        if m != 4:
            return Z_DATA_ERROR
        r = self._codec.total_bytes_in
        w = self._codec.total_bytes_out
        self.reset()
        self._codec.total_bytes_in = r
        self._codec.total_bytes_out = w
        self.mode = self.__BLOCKS
        return Z_OK

    def sync_point(self) -> int:
        return self.blocks.sync_point()