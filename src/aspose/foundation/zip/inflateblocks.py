from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import adler
    from aspose.foundation.zip import sharedutils
    from aspose.foundation.zip import zlibconstants
else:
    adler = _lazy_import(globals(), 'adler', 'aspose.foundation.zip', 'adler')
    sharedutils = _lazy_import(globals(), 'sharedutils', 'aspose.foundation.zip', 'sharedutils')
    zlibconstants = _lazy_import(globals(), 'zlibconstants', 'aspose.foundation.zip', 'zlibconstants')


def _i32(v: int) -> int:
    return ((v + 0x80000000) & 0xFFFFFFFF) - 0x80000000


def _copy(src, src_index: int, dst, dst_index: int, count: int) -> None:
    for i in range(count):
        dst[dst_index + i] = src[src_index + i]


class InflateBlocks:
    __MANY = 1440
    __inflate_mask = [0, 1, 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767, 65535]
    border = [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15]
    __TYPE = 0
    __LENS = 1
    __STORED = 2
    __TABLE = 3
    __BTREE = 4
    __DTREE = 5
    __CODES = 6
    __DRY = 7
    __DONE = 8
    __BAD = 9

    def __init__(self, codec: "ZlibCodec", checkfn: object, w: int) -> None:
        from aspose.foundation.zip.inflatecodes import InflateCodes
        from aspose.foundation.zip.inftree import InfTree

        self.mode = 0
        self.left = 0
        self.table = 0
        self.index = 0
        self.blens = None
        self.bb = [0]
        self.tb = [0]
        self.codes = InflateCodes()
        self.last = 0
        self._codec = codec
        self.bitk = 0
        self.bitb = 0
        self.hufts = [0] * (self.__MANY * 3)
        self.window = [0] * w
        self.end = w
        self.read = 0
        self.write = 0
        self.checkfn = checkfn
        self.check = 0
        self.inftree = InfTree()
        self.mode = self.__TYPE
        self.reset(None)

    def _free_space(self, q: int) -> int:
        return self.read - q - 1 if q < self.read else self.end - q

    def _save(self, b: int, k: int, p: int, n: int, q: int) -> None:
        self.bitb = b
        self.bitk = k
        self._codec.available_bytes_in = n
        self._codec.total_bytes_in += p - self._codec.next_in
        self._codec.next_in = p
        self.write = q

    def _save_and_flush(self, r: int, b: int, k: int, p: int, n: int, q: int) -> int:
        self._save(b, k, p, n, q)
        return self.flush(r)

    def flush(self, r: int) -> int:
        p = self._codec.next_out
        q = self.read
        n = (self.write if q <= self.write else self.end) - q
        if n > self._codec.available_bytes_out:
            n = self._codec.available_bytes_out

        if r == zlibconstants.Z_BUF_ERROR:
            r = zlibconstants.Z_OK

        self._codec.available_bytes_out -= n
        self._codec.total_bytes_out += n

        if self.checkfn is not None:
            self.check = adler.adler_32(self.check, self.window, q, n)
            self._codec._Adler32 = self.check

        _copy(self.window, q, self._codec.output_buffer, p, n)
        p += n
        q += n

        if q == self.end:
            q = 0
            if self.write == self.end:
                self.write = 0

            n = self.write - q
            if n > self._codec.available_bytes_out:
                n = self._codec.available_bytes_out

            if n != 0 and r == zlibconstants.Z_BUF_ERROR:
                r = zlibconstants.Z_OK

            self._codec.available_bytes_out -= n
            self._codec.total_bytes_out += n

            if self.checkfn is not None:
                self.check = adler.adler_32(self.check, self.window, q, n)
                self._codec._Adler32 = self.check

            _copy(self.window, q, self._codec.output_buffer, p, n)
            p += n
            q += n

        self._codec.next_out = p
        self.read = q
        return r

    def free(self) -> None:
        self.reset(None)
        self.window = None
        self.hufts = None

    def process(self, r: int) -> int:
        from aspose.foundation.zip.inftree import InfTree

        p = self._codec.next_in
        n = self._codec.available_bytes_in
        b = self.bitb
        k = self.bitk
        q = self.write
        m = self._free_space(q)

        while True:
            if self.mode == self.__TYPE:
                while k < 3:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        return self._save_and_flush(r, b, k, p, n, q)
                    n -= 1
                    b = _i32(b | ((self._codec.input_buffer[p] & 0xFF) << k))
                    p += 1
                    k += 8
                t = b & 7
                self.last = t & 1
                kind = sharedutils.ur_shift(t, 1)
                if kind == 0:
                    b = sharedutils.ur_shift(b, 3)
                    k -= 3
                    t = k & 7
                    b = sharedutils.ur_shift(b, t)
                    k -= t
                    self.mode = self.__LENS
                elif kind == 1:
                    bl = [0]
                    bd = [0]
                    tl = [None]
                    td = [None]
                    InfTree.inflate_trees_fixed(bl, bd, tl, td, self._codec)
                    self.codes.init(bl[0], bd[0], tl[0], 0, td[0], 0)
                    b = sharedutils.ur_shift(b, 3)
                    k -= 3
                    self.mode = self.__CODES
                elif kind == 2:
                    b = sharedutils.ur_shift(b, 3)
                    k -= 3
                    self.mode = self.__TABLE
                else:
                    b = sharedutils.ur_shift(b, 3)
                    k -= 3
                    self.mode = self.__BAD
                    self._codec.message = "invalid block type"
                    r = zlibconstants.Z_DATA_ERROR
                    return self._save_and_flush(r, b, k, p, n, q)

            elif self.mode == self.__LENS:
                while k < 32:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        return self._save_and_flush(r, b, k, p, n, q)
                    n -= 1
                    b = _i32(b | ((self._codec.input_buffer[p] & 0xFF) << k))
                    p += 1
                    k += 8

                if (sharedutils.ur_shift(~b, 16) & 0xFFFF) != (b & 0xFFFF):
                    self.mode = self.__BAD
                    self._codec.message = "invalid stored block lengths"
                    r = zlibconstants.Z_DATA_ERROR
                    return self._save_and_flush(r, b, k, p, n, q)

                self.left = b & 0xFFFF
                b = 0
                k = 0
                if self.left != 0:
                    self.mode = self.__STORED
                elif self.last != 0:
                    self.mode = self.__DRY
                else:
                    self.mode = self.__TYPE

            elif self.mode == self.__STORED:
                if n == 0:
                    return self._save_and_flush(r, b, k, p, n, q)

                if m == 0:
                    if q == self.end and self.read != 0:
                        q = 0
                        m = self._free_space(q)
                    if m == 0:
                        self.write = q
                        r = self.flush(r)
                        q = self.write
                        m = self._free_space(q)
                        if q == self.end and self.read != 0:
                            q = 0
                            m = self._free_space(q)
                        if m == 0:
                            return self._save_and_flush(r, b, k, p, n, q)

                r = zlibconstants.Z_OK

                t = self.left
                if t > n:
                    t = n
                if t > m:
                    t = m
                _copy(self._codec.input_buffer, p, self.window, q, t)
                p += t
                n -= t
                q += t
                m -= t
                self.left -= t
                if self.left == 0:
                    self.mode = self.__DRY if self.last != 0 else self.__TYPE

            elif self.mode == self.__TABLE:
                while k < 14:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        return self._save_and_flush(r, b, k, p, n, q)
                    n -= 1
                    b = _i32(b | ((self._codec.input_buffer[p] & 0xFF) << k))
                    p += 1
                    k += 8

                self.table = b & 0x3FFF
                t = self.table
                if (t & 0x1F) > 29 or ((t >> 5) & 0x1F) > 29:
                    self.mode = self.__BAD
                    self._codec.message = "too many length or distance symbols"
                    r = zlibconstants.Z_DATA_ERROR
                    return self._save_and_flush(r, b, k, p, n, q)

                t = 258 + (t & 0x1F) + ((t >> 5) & 0x1F)
                if self.blens is None or len(self.blens) < t:
                    self.blens = [0] * t
                else:
                    for i in range(t):
                        self.blens[i] = 0

                b = sharedutils.ur_shift(b, 14)
                k -= 14

                self.index = 0
                self.mode = self.__BTREE

            elif self.mode == self.__BTREE:
                while self.index < 4 + sharedutils.ur_shift(self.table, 10):
                    while k < 3:
                        if n != 0:
                            r = zlibconstants.Z_OK
                        else:
                            return self._save_and_flush(r, b, k, p, n, q)
                        n -= 1
                        b = _i32(b | ((self._codec.input_buffer[p] & 0xFF) << k))
                        p += 1
                        k += 8

                    self.blens[self.border[self.index]] = b & 7
                    self.index += 1

                    b = sharedutils.ur_shift(b, 3)
                    k -= 3

                while self.index < 19:
                    self.blens[self.border[self.index]] = 0
                    self.index += 1

                self.bb[0] = 7
                t = self.inftree.inflate_trees_bits(self.blens, self.bb, self.tb, self.hufts, self._codec)
                if t != zlibconstants.Z_OK:
                    r = t
                    if r == zlibconstants.Z_DATA_ERROR:
                        self.blens = None
                        self.mode = self.__BAD
                    return self._save_and_flush(r, b, k, p, n, q)

                self.index = 0
                self.mode = self.__DTREE

            elif self.mode == self.__DTREE:
                while True:
                    t = self.table
                    if self.index >= 258 + (t & 0x1F) + ((t >> 5) & 0x1F):
                        break

                    t = self.bb[0]

                    while k < t:
                        if n != 0:
                            r = zlibconstants.Z_OK
                        else:
                            return self._save_and_flush(r, b, k, p, n, q)
                        n -= 1
                        b = _i32(b | ((self._codec.input_buffer[p] & 0xFF) << k))
                        p += 1
                        k += 8

                    t = self.hufts[(self.tb[0] + (b & self.__inflate_mask[t])) * 3 + 1]
                    c = self.hufts[(self.tb[0] + (b & self.__inflate_mask[t])) * 3 + 2]

                    if c < 16:
                        b = sharedutils.ur_shift(b, t)
                        k -= t
                        self.blens[self.index] = c
                        self.index += 1
                    else:
                        i = 7 if c == 18 else c - 14
                        j = 11 if c == 18 else 3

                        while k < t + i:
                            if n != 0:
                                r = zlibconstants.Z_OK
                            else:
                                return self._save_and_flush(r, b, k, p, n, q)
                            n -= 1
                            b = _i32(b | ((self._codec.input_buffer[p] & 0xFF) << k))
                            p += 1
                            k += 8

                        b = sharedutils.ur_shift(b, t)
                        k -= t

                        j += b & self.__inflate_mask[i]

                        b = sharedutils.ur_shift(b, i)
                        k -= i

                        i = self.index
                        t = self.table
                        if i + j > 258 + (t & 0x1F) + ((t >> 5) & 0x1F) or (c == 16 and i < 1):
                            self.blens = None
                            self.mode = self.__BAD
                            self._codec.message = "invalid bit length repeat"
                            r = zlibconstants.Z_DATA_ERROR
                            return self._save_and_flush(r, b, k, p, n, q)

                        c = self.blens[i - 1] if c == 16 else 0
                        while True:
                            self.blens[i] = c
                            i += 1
                            j -= 1
                            if j == 0:
                                break
                        self.index = i

                self.tb[0] = -1

                bl = [9]
                bd = [6]
                tl = [0]
                td = [0]

                t = self.table
                t = self.inftree.inflate_trees_dynamic(
                    257 + (t & 0x1F),
                    1 + ((t >> 5) & 0x1F),
                    self.blens,
                    bl,
                    bd,
                    tl,
                    td,
                    self.hufts,
                    self._codec,
                )

                if t != zlibconstants.Z_OK:
                    if t == zlibconstants.Z_DATA_ERROR:
                        self.blens = None
                        self.mode = self.__BAD
                    r = t
                    return self._save_and_flush(r, b, k, p, n, q)

                self.codes.init(bl[0], bd[0], self.hufts, tl[0], self.hufts, td[0])
                self.mode = self.__CODES

            elif self.mode == self.__CODES:
                self._save(b, k, p, n, q)

                r = self.codes.process(self, r)
                if r != zlibconstants.Z_STREAM_END:
                    return self.flush(r)

                r = zlibconstants.Z_OK
                p = self._codec.next_in
                n = self._codec.available_bytes_in
                b = self.bitb
                k = self.bitk
                q = self.write
                m = self._free_space(q)

                self.mode = self.__TYPE if self.last == 0 else self.__DRY

            elif self.mode == self.__DRY:
                self.write = q
                r = self.flush(r)
                q = self.write
                m = self._free_space(q)
                if self.read != self.write:
                    return self._save_and_flush(r, b, k, p, n, q)
                self.mode = self.__DONE

            elif self.mode == self.__DONE:
                r = zlibconstants.Z_STREAM_END
                return self._save_and_flush(r, b, k, p, n, q)

            elif self.mode == self.__BAD:
                r = zlibconstants.Z_DATA_ERROR
                return self._save_and_flush(r, b, k, p, n, q)

            else:
                r = zlibconstants.Z_STREAM_ERROR
                return self._save_and_flush(r, b, k, p, n, q)

    def reset(self, c: list[int]) -> None:
        if c is not None:
            c[0] = self.check

        self.mode = self.__TYPE
        self.bitk = 0
        self.bitb = 0
        self.read = 0
        self.write = 0

        if self.checkfn is not None:
            self.check = adler.adler_32(0, None, 0, 0)
            self._codec._Adler32 = self.check

    def set_dictionary(self, d: list[int], start: int, n: int) -> None:
        _copy(d, start, self.window, 0, n)
        self.read = n
        self.write = n

    def sync_point(self) -> int:
        return 1 if self.mode == self.__LENS else 0


InflateBlocks._InflateBlocks__inflate_mask  # noqa: B018