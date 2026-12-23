from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import sharedutils
    from aspose.foundation.zip import zlibconstants
else:
    sharedutils = _lazy_import(globals(), 'sharedutils', 'aspose.foundation.zip', 'sharedutils')
    zlibconstants = _lazy_import(globals(), 'zlibconstants', 'aspose.foundation.zip', 'zlibconstants')

if TYPE_CHECKING:
    from aspose.foundation.zip.inflateblocks import InflateBlocks
    from aspose.foundation.zip.zlibcodec import ZlibCodec


class InflateCodes:
    __inflate_mask = [0, 1, 3, 7, 15, 31, 63, 127, 255, 511, 1023, 2047, 4095, 8191, 16383, 32767, 65535]
    __START = 0
    __LEN = 1
    __LENEXT = 2
    __DIST = 3
    __DISTEXT = 4
    __COPY = 5
    __LIT = 6
    __WASH = 7
    __END = 8
    __BADCODE = 9

    def __init__(self) -> None:
        self.mode = 0
        self.len = 0
        self.tree = None
        self.tree_index = 0
        self.need = 0
        self.lit = 0
        self.get_Renamed = 0
        self.dist = 0
        self.lbits = 0
        self.dbits = 0
        self.ltree = None
        self.ltree_index = 0
        self.dtree = None
        self.dtree_index = 0

    def inflate_fast(self, bl: int, bd: int, tl: list[int], tl_index: int, td: list[int], td_index: int, s: InflateBlocks, z: ZlibCodec) -> int:
        mask = self.__inflate_mask
        p = z.next_in
        n = z.available_bytes_in
        b = s.bitb
        k = s.bitk
        q = s.write
        m = (s.read - q - 1) if q < s.read else (s.end - q)

        ml = mask[bl]
        md = mask[bd]

        first = True
        while first or (m >= 258 and n >= 10):
            first = False
            while k < 20:
                n -= 1
                b |= (z.input_buffer[p] & 0xFF) << k
                p += 1
                k += 8

            t = b & ml
            tp = tl
            tp_index = tl_index
            tp_index_t_3 = (tp_index + t) * 3
            e = tp[tp_index_t_3]
            if e == 0:
                b >>= tp[tp_index_t_3 + 1]
                k -= tp[tp_index_t_3 + 1]
                s.window[q] = tp[tp_index_t_3 + 2] & 0xFF
                q += 1
                m -= 1
                continue

            while True:
                b >>= tp[tp_index_t_3 + 1]
                k -= tp[tp_index_t_3 + 1]

                if (e & 16) != 0:
                    e &= 15
                    c = tp[tp_index_t_3 + 2] + (b & mask[e])

                    b >>= e
                    k -= e

                    while k < 15:
                        n -= 1
                        b |= (z.input_buffer[p] & 0xFF) << k
                        p += 1
                        k += 8

                    t = b & md
                    tp = td
                    tp_index = td_index
                    tp_index_t_3 = (tp_index + t) * 3
                    e = tp[tp_index_t_3]

                    while True:
                        b >>= tp[tp_index_t_3 + 1]
                        k -= tp[tp_index_t_3 + 1]

                        if (e & 16) != 0:
                            e &= 15
                            while k < e:
                                n -= 1
                                b |= (z.input_buffer[p] & 0xFF) << k
                                p += 1
                                k += 8

                            d = tp[tp_index_t_3 + 2] + (b & mask[e])

                            b >>= e
                            k -= e

                            m -= c
                            if q >= d:
                                r = q - d
                                if q - r > 0 and 2 > (q - r):
                                    s.window[q] = s.window[r]
                                    q += 1
                                    r += 1
                                    s.window[q] = s.window[r]
                                    q += 1
                                    r += 1
                                    c -= 2
                                else:
                                    s.window[q:q + 2] = s.window[r:r + 2]
                                    q += 2
                                    r += 2
                                    c -= 2
                            else:
                                r = q - d
                                while True:
                                    r += s.end
                                    if r >= 0:
                                        break
                                e = s.end - r
                                if c > e:
                                    c -= e
                                    if q - r > 0 and e > (q - r):
                                        while True:
                                            s.window[q] = s.window[r]
                                            q += 1
                                            r += 1
                                            e -= 1
                                            if e == 0:
                                                break
                                    else:
                                        s.window[q:q + e] = s.window[r:r + e]
                                        q += e
                                        r += e
                                        e = 0
                                    r = 0

                            if q - r > 0 and c > (q - r):
                                while True:
                                    s.window[q] = s.window[r]
                                    q += 1
                                    r += 1
                                    c -= 1
                                    if c == 0:
                                        break
                            else:
                                s.window[q:q + c] = s.window[r:r + c]
                                q += c
                                r += c
                                c = 0
                            break
                        elif (e & 64) == 0:
                            t += tp[tp_index_t_3 + 2]
                            t += (b & mask[e])
                            tp_index_t_3 = (tp_index + t) * 3
                            e = tp[tp_index_t_3]
                        else:
                            z.message = "invalid distance code"

                            c = z.available_bytes_in - n
                            c = (k >> 3) if (k >> 3) < c else c
                            n += c
                            p -= c
                            k -= (c << 3)

                            s.bitb = b
                            s.bitk = k
                            z.available_bytes_in = n
                            z.total_bytes_in += p - z.next_in
                            z.next_in = p
                            s.write = q

                            return zlibconstants.Z_DATA_ERROR

                    break

                if (e & 64) == 0:
                    t += tp[tp_index_t_3 + 2]
                    t += (b & mask[e])
                    tp_index_t_3 = (tp_index + t) * 3
                    e = tp[tp_index_t_3]
                    if e == 0:
                        b >>= tp[tp_index_t_3 + 1]
                        k -= tp[tp_index_t_3 + 1]

                        s.window[q] = tp[tp_index_t_3 + 2] & 0xFF
                        q += 1
                        m -= 1
                        break
                elif (e & 32) != 0:
                    c = z.available_bytes_in - n
                    c = (k >> 3) if (k >> 3) < c else c
                    n += c
                    p -= c
                    k -= (c << 3)

                    s.bitb = b
                    s.bitk = k
                    z.available_bytes_in = n
                    z.total_bytes_in += p - z.next_in
                    z.next_in = p
                    s.write = q

                    return zlibconstants.Z_STREAM_END
                else:
                    z.message = "invalid literal/length code"

                    c = z.available_bytes_in - n
                    c = (k >> 3) if (k >> 3) < c else c
                    n += c
                    p -= c
                    k -= (c << 3)

                    s.bitb = b
                    s.bitk = k
                    z.available_bytes_in = n
                    z.total_bytes_in += p - z.next_in
                    z.next_in = p
                    s.write = q

                    return zlibconstants.Z_DATA_ERROR

        c = z.available_bytes_in - n
        c = (k >> 3) if (k >> 3) < c else c
        n += c
        p -= c
        k -= (c << 3)

        s.bitb = b
        s.bitk = k
        z.available_bytes_in = n
        z.total_bytes_in += p - z.next_in
        z.next_in = p
        s.write = q

        return zlibconstants.Z_OK

    def init(self, bl: int, bd: int, tl: list[int], tl_index: int, td: list[int], td_index: int) -> None:
        self.mode = self.__START
        self.lbits = bl & 0xFF
        self.dbits = bd & 0xFF
        self.ltree = tl
        self.ltree_index = tl_index
        self.dtree = td
        self.dtree_index = td_index
        self.tree = None

    def process(self, blocks: InflateBlocks, r: int) -> int:
        mask = self.__inflate_mask
        z = blocks._codec

        p = z.next_in
        n = z.available_bytes_in
        b = blocks.bitb
        k = blocks.bitk
        q = blocks.write
        m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

        while True:
            mode = self.mode

            if mode == self.__START:
                if m >= 258 and n >= 10:
                    blocks.bitb = b
                    blocks.bitk = k
                    z.available_bytes_in = n
                    z.total_bytes_in += p - z.next_in
                    z.next_in = p
                    blocks.write = q
                    r = self.inflate_fast(self.lbits, self.dbits, self.ltree, self.ltree_index, self.dtree, self.dtree_index, blocks, z)

                    p = z.next_in
                    n = z.available_bytes_in
                    b = blocks.bitb
                    k = blocks.bitk
                    q = blocks.write
                    m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

                    if r != zlibconstants.Z_OK:
                        self.mode = self.__WASH if r == zlibconstants.Z_STREAM_END else self.__BADCODE
                        continue

                self.need = self.lbits
                self.tree = self.ltree
                self.tree_index = self.ltree_index
                self.mode = self.__LEN
                continue

            elif mode == self.__LEN:
                j = self.need

                while k < j:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        blocks.bitb = b
                        blocks.bitk = k
                        z.available_bytes_in = n
                        z.total_bytes_in += p - z.next_in
                        z.next_in = p
                        blocks.write = q
                        return blocks.flush(r)
                    n -= 1
                    b |= (z.input_buffer[p] & 0xFF) << k
                    p += 1
                    k += 8

                tindex = (self.tree_index + (b & mask[j])) * 3

                b = sharedutils.ur_shift(b, self.tree[tindex + 1])
                k -= self.tree[tindex + 1]

                e = self.tree[tindex]

                if e == 0:
                    self.lit = self.tree[tindex + 2]
                    self.mode = self.__LIT
                    continue
                if (e & 16) != 0:
                    self.get_Renamed = e & 15
                    self.len = self.tree[tindex + 2]
                    self.mode = self.__LENEXT
                    continue
                if (e & 64) == 0:
                    self.need = e
                    self.tree_index = tindex // 3 + self.tree[tindex + 2]
                    continue
                if (e & 32) != 0:
                    self.mode = self.__WASH
                    continue
                self.mode = self.__BADCODE
                z.message = "invalid literal/length code"
                r = zlibconstants.Z_DATA_ERROR

                blocks.bitb = b
                blocks.bitk = k
                z.available_bytes_in = n
                z.total_bytes_in += p - z.next_in
                z.next_in = p
                blocks.write = q
                return blocks.flush(r)

            elif mode == self.__LENEXT:
                j = self.get_Renamed

                while k < j:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        blocks.bitb = b
                        blocks.bitk = k
                        z.available_bytes_in = n
                        z.total_bytes_in += p - z.next_in
                        z.next_in = p
                        blocks.write = q
                        return blocks.flush(r)
                    n -= 1
                    b |= (z.input_buffer[p] & 0xFF) << k
                    p += 1
                    k += 8

                self.len += (b & mask[j])

                b >>= j
                k -= j

                self.need = self.dbits
                self.tree = self.dtree
                self.tree_index = self.dtree_index
                self.mode = self.__DIST
                continue

            elif mode == self.__DIST:
                j = self.need

                while k < j:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        blocks.bitb = b
                        blocks.bitk = k
                        z.available_bytes_in = n
                        z.total_bytes_in += p - z.next_in
                        z.next_in = p
                        blocks.write = q
                        return blocks.flush(r)
                    n -= 1
                    b |= (z.input_buffer[p] & 0xFF) << k
                    p += 1
                    k += 8

                tindex = (self.tree_index + (b & mask[j])) * 3

                b >>= self.tree[tindex + 1]
                k -= self.tree[tindex + 1]

                e = self.tree[tindex]
                if (e & 16) != 0:
                    self.get_Renamed = e & 15
                    self.dist = self.tree[tindex + 2]
                    self.mode = self.__DISTEXT
                    continue
                if (e & 64) == 0:
                    self.need = e
                    self.tree_index = tindex // 3 + self.tree[tindex + 2]
                    continue
                self.mode = self.__BADCODE
                z.message = "invalid distance code"
                r = zlibconstants.Z_DATA_ERROR

                blocks.bitb = b
                blocks.bitk = k
                z.available_bytes_in = n
                z.total_bytes_in += p - z.next_in
                z.next_in = p
                blocks.write = q
                return blocks.flush(r)

            elif mode == self.__DISTEXT:
                j = self.get_Renamed

                while k < j:
                    if n != 0:
                        r = zlibconstants.Z_OK
                    else:
                        blocks.bitb = b
                        blocks.bitk = k
                        z.available_bytes_in = n
                        z.total_bytes_in += p - z.next_in
                        z.next_in = p
                        blocks.write = q
                        return blocks.flush(r)
                    n -= 1
                    b |= (z.input_buffer[p] & 0xFF) << k
                    p += 1
                    k += 8

                self.dist += (b & mask[j])

                b >>= j
                k -= j

                self.mode = self.__COPY
                continue

            elif mode == self.__COPY:
                f = q - self.dist
                while f < 0:
                    f += blocks.end
                while self.len != 0:
                    if m == 0:
                        if q == blocks.end and blocks.read != 0:
                            q = 0
                            m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)
                        if m == 0:
                            blocks.write = q
                            r = blocks.flush(r)
                            q = blocks.write
                            m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

                            if q == blocks.end and blocks.read != 0:
                                q = 0
                                m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

                            if m == 0:
                                blocks.bitb = b
                                blocks.bitk = k
                                z.available_bytes_in = n
                                z.total_bytes_in += p - z.next_in
                                z.next_in = p
                                blocks.write = q
                                return blocks.flush(r)

                    blocks.window[q] = blocks.window[f]
                    q += 1
                    m -= 1
                    f += 1

                    if f == blocks.end:
                        f = 0
                    self.len -= 1
                self.mode = self.__START
                continue

            elif mode == self.__LIT:
                if m == 0:
                    if q == blocks.end and blocks.read != 0:
                        q = 0
                        m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)
                    if m == 0:
                        blocks.write = q
                        r = blocks.flush(r)
                        q = blocks.write
                        m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

                        if q == blocks.end and blocks.read != 0:
                            q = 0
                            m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

                        if m == 0:
                            blocks.bitb = b
                            blocks.bitk = k
                            z.available_bytes_in = n
                            z.total_bytes_in += p - z.next_in
                            z.next_in = p
                            blocks.write = q
                            return blocks.flush(r)

                r = zlibconstants.Z_OK

                blocks.window[q] = self.lit & 0xFF
                q += 1
                m -= 1

                self.mode = self.__START
                continue

            elif mode == self.__WASH:
                if k > 7:
                    k -= 8
                    n += 1
                    p -= 1

                blocks.write = q
                r = blocks.flush(r)
                q = blocks.write
                m = (blocks.read - q - 1) if q < blocks.read else (blocks.end - q)

                if blocks.read != blocks.write:
                    blocks.bitb = b
                    blocks.bitk = k
                    z.available_bytes_in = n
                    z.total_bytes_in += p - z.next_in
                    z.next_in = p
                    blocks.write = q
                    return blocks.flush(r)
                self.mode = self.__END
                continue

            elif mode == self.__END:
                r = zlibconstants.Z_STREAM_END
                blocks.bitb = b
                blocks.bitk = k
                z.available_bytes_in = n
                z.total_bytes_in += p - z.next_in
                z.next_in = p
                blocks.write = q
                return blocks.flush(r)

            elif mode == self.__BADCODE:
                r = zlibconstants.Z_DATA_ERROR

                blocks.bitb = b
                blocks.bitk = k
                z.available_bytes_in = n
                z.total_bytes_in += p - z.next_in
                z.next_in = p
                blocks.write = q
                return blocks.flush(r)

            else:
                r = zlibconstants.Z_STREAM_ERROR

                blocks.bitb = b
                blocks.bitk = k
                z.available_bytes_in = n
                z.total_bytes_in += p - z.next_in
                z.next_in = p
                blocks.write = q
                return blocks.flush(r)