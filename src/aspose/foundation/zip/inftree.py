from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import sharedutils
else:
    sharedutils = _lazy_import(globals(), 'sharedutils', 'aspose.foundation.zip', 'sharedutils')

if TYPE_CHECKING:
    from aspose.foundation.zip.zlibcodec import ZlibCodec


def _sbyte(value: int) -> int:
    return ((value + 128) & 0xFF) - 128


class InfTree:
    __MANY: int = 1440
    __Z_OK: int = 0
    __Z_STREAM_END: int = 1
    __Z_NEED_DICT: int = 2
    __Z_ERRNO: int = -1
    __Z_STREAM_ERROR: int = -2
    __Z_DATA_ERROR: int = -3
    __Z_MEM_ERROR: int = -4
    __Z_BUF_ERROR: int = -5
    __Z_VERSION_ERROR: int = -6
    fixed_bl: int = 9
    fixed_bd: int = 5
    fixed_tl: list[int] = [
    96, 7, 256, 0, 8, 80, 0, 8, 16, 84, 8, 115, 82, 7, 31, 0, 8, 112, 0, 8, 48, 0, 9, 192, 80, 7,
    10, 0, 8, 96, 0, 8, 32, 0, 9, 160, 0, 8, 0, 0, 8, 128, 0, 8, 64, 0, 9, 224, 80, 7, 6, 0, 8, 88,
    0, 8, 24, 0, 9, 144, 83, 7, 59, 0, 8, 120, 0, 8, 56, 0, 9, 208, 81, 7, 17, 0, 8, 104, 0, 8, 40,
    0, 9, 176, 0, 8, 8, 0, 8, 136, 0, 8, 72, 0, 9, 240, 80, 7, 4, 0, 8, 84, 0, 8, 20, 85, 8, 227,
    83, 7, 43, 0, 8, 116, 0, 8, 52, 0, 9, 200, 81, 7, 13, 0, 8, 100, 0, 8, 36, 0, 9, 168, 0, 8, 4,
    0, 8, 132, 0, 8, 68, 0, 9, 232, 80, 7, 8, 0, 8, 92, 0, 8, 28, 0, 9, 152, 84, 7, 83, 0, 8, 124,
    0, 8, 60, 0, 9, 216, 82, 7, 23, 0, 8, 108, 0, 8, 44, 0, 9, 184, 0, 8, 12, 0, 8, 140, 0, 8, 76,
    0, 9, 248, 80, 7, 3, 0, 8, 82, 0, 8, 18, 85, 8, 163, 83, 7, 35, 0, 8, 114, 0, 8, 50, 0, 9, 196,
    81, 7, 11, 0, 8, 98, 0, 8, 34, 0, 9, 164, 0, 8, 2, 0, 8, 130, 0, 8, 66, 0, 9, 228, 80, 7, 7, 0,
    8, 90, 0, 8, 26, 0, 9, 148, 84, 7, 67, 0, 8, 122, 0, 8, 58, 0, 9, 212, 82, 7, 19, 0, 8, 106, 0,
    8, 42, 0, 9, 180, 0, 8, 10, 0, 8, 138, 0, 8, 74, 0, 9, 244, 80, 7, 5, 0, 8, 86, 0, 8, 22, 192,
    8, 0, 83, 7, 51, 0, 8, 118, 0, 8, 54, 0, 9, 204, 81, 7, 15, 0, 8, 102, 0, 8, 38, 0, 9, 172, 0,
    8, 6, 0, 8, 134, 0, 8, 70, 0, 9, 236, 80, 7, 9, 0, 8, 94, 0, 8, 30, 0, 9, 156, 84, 7, 99, 0, 8,
    126, 0, 8, 62, 0, 9, 220, 82, 7, 27, 0, 8, 110, 0, 8, 46, 0, 9, 188, 0, 8, 14, 0, 8, 142, 0, 8,
    78, 0, 9, 252, 96, 7, 256, 0, 8, 81, 0, 8, 17, 85, 8, 131, 82, 7, 31, 0, 8, 113, 0, 8, 49, 0, 9,
    194, 80, 7, 10, 0, 8, 97, 0, 8, 33, 0, 9, 162, 0, 8, 1, 0, 8, 129, 0, 8, 65, 0, 9, 226, 80, 7,
    6, 0, 8, 89, 0, 8, 25, 0, 9, 146, 83, 7, 59, 0, 8, 121, 0, 8, 57, 0, 9, 210, 81, 7, 17, 0, 8,
    105, 0, 8, 41, 0, 9, 178, 0, 8, 9, 0, 8, 137, 0, 8, 73, 0, 9, 242, 80, 7, 4, 0, 8, 85, 0, 8, 21,
    80, 8, 258, 83, 7, 43, 0, 8, 117, 0, 8, 53, 0, 9, 202, 81, 7, 13, 0, 8, 101, 0, 8, 37, 0, 9,
    170, 0, 8, 5, 0, 8, 133, 0, 8, 69, 0, 9, 234, 80, 7, 8, 0, 8, 93, 0, 8, 29, 0, 9, 154, 84, 7,
    83, 0, 8, 125, 0, 8, 61, 0, 9, 218, 82, 7, 23, 0, 8, 109, 0, 8, 45, 0, 9, 186, 0, 8, 13, 0, 8,
    141, 0, 8, 77, 0, 9, 250, 80, 7, 3, 0, 8, 83, 0, 8, 19, 85, 8, 195, 83, 7, 35, 0, 8, 115, 0, 8,
    51, 0, 9, 198, 81, 7, 11, 0, 8, 99, 0, 8, 35, 0, 9, 166, 0, 8, 3, 0, 8, 131, 0, 8, 67, 0, 9,
    230, 80, 7, 7, 0, 8, 91, 0, 8, 27, 0, 9, 150, 84, 7, 67, 0, 8, 123, 0, 8, 59, 0, 9, 214, 82, 7,
    19, 0, 8, 107, 0, 8, 43, 0, 9, 182, 0, 8, 11, 0, 8, 139, 0, 8, 75, 0, 9, 246, 80, 7, 5, 0, 8,
    87, 0, 8, 23, 192, 8, 0, 83, 7, 51, 0, 8, 119, 0, 8, 55, 0, 9, 206, 81, 7, 15, 0, 8, 103, 0, 8,
    39, 0, 9, 174, 0, 8, 7, 0, 8, 135, 0, 8, 71, 0, 9, 238, 80, 7, 9, 0, 8, 95, 0, 8, 31, 0, 9, 158,
    84, 7, 99, 0, 8, 127, 0, 8, 63, 0, 9, 222, 82, 7, 27, 0, 8, 111, 0, 8, 47, 0, 9, 190, 0, 8, 15,
    0, 8, 143, 0, 8, 79, 0, 9, 254, 96, 7, 256, 0, 8, 80, 0, 8, 16, 84, 8, 115, 82, 7, 31, 0, 8,
    112, 0, 8, 48, 0, 9, 193, 80, 7, 10, 0, 8, 96, 0, 8, 32, 0, 9, 161, 0, 8, 0, 0, 8, 128, 0, 8,
    64, 0, 9, 225, 80, 7, 6, 0, 8, 88, 0, 8, 24, 0, 9, 145, 83, 7, 59, 0, 8, 120, 0, 8, 56, 0, 9,
    209, 81, 7, 17, 0, 8, 104, 0, 8, 40, 0, 9, 177, 0, 8, 8, 0, 8, 136, 0, 8, 72, 0, 9, 241, 80, 7,
    4, 0, 8, 84, 0, 8, 20, 85, 8, 227, 83, 7, 43, 0, 8, 116, 0, 8, 52, 0, 9, 201, 81, 7, 13, 0, 8,
    100, 0, 8, 36, 0, 9, 169, 0, 8, 4, 0, 8, 132, 0, 8, 68, 0, 9, 233, 80, 7, 8, 0, 8, 92, 0, 8, 28,
    0, 9, 153, 84, 7, 83, 0, 8, 124, 0, 8, 60, 0, 9, 217, 82, 7, 23, 0, 8, 108, 0, 8, 44, 0, 9, 185,
    0, 8, 12, 0, 8, 140, 0, 8, 76, 0, 9, 249, 80, 7, 3, 0, 8, 82, 0, 8, 18, 85, 8, 163, 83, 7, 35,
    0, 8, 114, 0, 8, 50, 0, 9, 197, 81, 7, 11, 0, 8, 98, 0, 8, 34, 0, 9, 165, 0, 8, 2, 0, 8, 130, 0,
    8, 66, 0, 9, 229, 80, 7, 7, 0, 8, 90, 0, 8, 26, 0, 9, 149, 84, 7, 67, 0, 8, 122, 0, 8, 58, 0, 9,
    213, 82, 7, 19, 0, 8, 106, 0, 8, 42, 0, 9, 181, 0, 8, 10, 0, 8, 138, 0, 8, 74, 0, 9, 245, 80, 7,
    5, 0, 8, 86, 0, 8, 22, 192, 8, 0, 83, 7, 51, 0, 8, 118, 0, 8, 54, 0, 9, 205, 81, 7, 15, 0, 8,
    102, 0, 8, 38, 0, 9, 173, 0, 8, 6, 0, 8, 134, 0, 8, 70, 0, 9, 237, 80, 7, 9, 0, 8, 94, 0, 8, 30,
    0, 9, 157, 84, 7, 99, 0, 8, 126, 0, 8, 62, 0, 9, 221, 82, 7, 27, 0, 8, 110, 0, 8, 46, 0, 9, 189,
    0, 8, 14, 0, 8, 142, 0, 8, 78, 0, 9, 253, 96, 7, 256, 0, 8, 81, 0, 8, 17, 85, 8, 131, 82, 7, 31,
    0, 8, 113, 0, 8, 49, 0, 9, 195, 80, 7, 10, 0, 8, 97, 0, 8, 33, 0, 9, 163, 0, 8, 1, 0, 8, 129, 0,
    8, 65, 0, 9, 227, 80, 7, 6, 0, 8, 89, 0, 8, 25, 0, 9, 147, 83, 7, 59, 0, 8, 121, 0, 8, 57, 0, 9,
    211, 81, 7, 17, 0, 8, 105, 0, 8, 41, 0, 9, 179, 0, 8, 9, 0, 8, 137, 0, 8, 73, 0, 9, 243, 80, 7,
    4, 0, 8, 85, 0, 8, 21, 80, 8, 258, 83, 7, 43, 0, 8, 117, 0, 8, 53, 0, 9, 203, 81, 7, 13, 0, 8,
    101, 0, 8, 37, 0, 9, 171, 0, 8, 5, 0, 8, 133, 0, 8, 69, 0, 9, 235, 80, 7, 8, 0, 8, 93, 0, 8, 29,
    0, 9, 155, 84, 7, 83, 0, 8, 125, 0, 8, 61, 0, 9, 219, 82, 7, 23, 0, 8, 109, 0, 8, 45, 0, 9, 187,
    0, 8, 13, 0, 8, 141, 0, 8, 77, 0, 9, 251, 80, 7, 3, 0, 8, 83, 0, 8, 19, 85, 8, 195, 83, 7, 35,
    0, 8, 115, 0, 8, 51, 0, 9, 199, 81, 7, 11, 0, 8, 99, 0, 8, 35, 0, 9, 167, 0, 8, 3, 0, 8, 131, 0,
    8, 67, 0, 9, 231, 80, 7, 7, 0, 8, 91, 0, 8, 27, 0, 9, 151, 84, 7, 67, 0, 8, 123, 0, 8, 59, 0, 9,
    215, 82, 7, 19, 0, 8, 107, 0, 8, 43, 0, 9, 183, 0, 8, 11, 0, 8, 139, 0, 8, 75, 0, 9, 247, 80, 7,
    5, 0, 8, 87, 0, 8, 23, 192, 8, 0, 83, 7, 51, 0, 8, 119, 0, 8, 55, 0, 9, 207, 81, 7, 15, 0, 8,
    103, 0, 8, 39, 0, 9, 175, 0, 8, 7, 0, 8, 135, 0, 8, 71, 0, 9, 239, 80, 7, 9, 0, 8, 95, 0, 8, 31,
    0, 9, 159, 84, 7, 99, 0, 8, 127, 0, 8, 63, 0, 9, 223, 82, 7, 27, 0, 8, 111, 0, 8, 47, 0, 9, 191,
    0, 8, 15, 0, 8, 143, 0, 8, 79, 0, 9, 255,
]
    fixed_td: list[int] = [
    80, 5, 1, 87, 5, 257, 83, 5, 17, 91, 5, 4097, 81, 5, 5, 89, 5, 1025, 85, 5, 65, 93, 5, 16385,
    80, 5, 3, 88, 5, 513, 84, 5, 33, 92, 5, 8193, 82, 5, 9, 90, 5, 2049, 86, 5, 129, 192, 5, 24577,
    80, 5, 2, 87, 5, 385, 83, 5, 25, 91, 5, 6145, 81, 5, 7, 89, 5, 1537, 85, 5, 97, 93, 5, 24577,
    80, 5, 4, 88, 5, 769, 84, 5, 49, 92, 5, 12289, 82, 5, 13, 90, 5, 3073, 86, 5, 193, 192, 5,
    24577,
]
    cplens: list[int] = [
    3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 15, 17, 19, 23, 27, 31, 35, 43, 51, 59, 67, 83, 99, 115, 131,
    163, 195, 227, 258, 0, 0,
]
    cplext: list[int] = [
    0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0, 112, 112,
]
    cpdist: list[int] = [
    1, 2, 3, 4, 5, 7, 9, 13, 17, 25, 33, 49, 65, 97, 129, 193, 257, 385, 513, 769, 1025, 1537, 2049,
    3073, 4097, 6145, 8193, 12289, 16385, 24577,
]
    cpdext: list[int] = [
    0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13,
    13,
]
    BMAX: int = 15

    def __init__(self) -> None:
        self.hn: list[int] = None
        self.v: list[int] = None
        self.c: list[int] = None
        self.r: list[int] = None
        self.u: list[int] = None
        self.x: list[int] = None

    def huft_build(self, b: list[int], bindex: int, n: int, s: int, d: list[int], e: list[int], t: list[int], m: list[int], hp: list[int], hn: list[int], v: list[int]) -> int:
        # Given a list of code lengths and a maximum table size, make a set of
        # tables to decode that set of codes.  Return Z_OK on success, Z_BUF_ERROR
        # if the given code set is incomplete (the tables are still built in this
        # case), Z_DATA_ERROR if the input is invalid (an over-subscribed set of
        # lengths), or Z_MEM_ERROR if not enough memory.

        # Generate counts for each bit length
        p = 0
        i = n
        while True:
            self.c[b[bindex + p]] += 1
            p += 1
            i -= 1  # assume all entries <= BMAX
            if i == 0:
                break

        if self.c[0] == n:
            # null input--all zero length codes
            t[0] = -1
            m[0] = 0
            return self.__Z_OK

        # Find minimum and maximum length, bound *m by those
        l = m[0]
        j = 1
        while j <= self.BMAX:
            if self.c[j] != 0:
                break
            j += 1
        k = j  # minimum code length
        if l < j:
            l = j
        i = self.BMAX
        while i != 0:
            if self.c[i] != 0:
                break
            i -= 1
        g = i  # maximum code length
        if l > i:
            l = i
        m[0] = l

        # Adjust last length count to fill out codes, if needed
        y = 1 << j
        while j < i:
            y -= self.c[j]
            if y < 0:
                return self.__Z_DATA_ERROR
            j += 1
            y <<= 1
        y -= self.c[i]
        if y < 0:
            return self.__Z_DATA_ERROR
        self.c[i] += y

        # Generate starting offsets into the value table for each length
        self.x[1] = 0
        j = 0
        p = 1
        xp = 2
        i -= 1
        while i != 0:
            # note that i == g from above
            j += self.c[p]
            self.x[xp] = j
            xp += 1
            p += 1
            i -= 1

        # Make a table of values in order of bit lengths
        i = 0
        p = 0
        while True:
            j = b[bindex + p]
            if j != 0:
                v[self.x[j]] = i
                self.x[j] += 1
            p += 1
            i += 1
            if not (i < n):
                break
        n = self.x[g]  # set n to length of v

        # Generate the Huffman codes and for each, make the table entries
        self.x[0] = 0
        i = 0
        p = 0  # grab values in bit order
        h = -1  # no tables yet--level -1
        w = -l  # bits decoded == (l * h)
        self.u[0] = 0
        q = 0
        z = 0

        # go through the bit lengths (k already is bits in shortest code)
        while k <= g:
            a = self.c[k]
            while a != 0:
                a -= 1
                # here i is the Huffman code of length k bits for value *p
                # make tables up to required level
                while k > w + l:
                    h += 1
                    w += l  # previous table always l bits
                    # compute minimum size table less than or equal to l bits
                    z = g - w
                    z = l if z > l else z  # table size upper limit
                    j = k - w
                    f = 1 << j
                    if f > a + 1:
                        # try a k-w bit table
                        # too few codes for k-w bit table
                        f -= a + 1  # deduct codes from patterns left
                        xp = k
                        if j < z:
                            while True:
                                j += 1
                                if not (j < z):
                                    break
                                # try smaller tables up to z bits
                                f <<= 1
                                xp += 1
                                if f <= self.c[xp]:
                                    break  # enough codes to use up j bits
                                f -= self.c[xp]  # else deduct codes from patterns
                    z = 1 << j  # table entries for j-bit table

                    # allocate new table
                    if hn[0] + z > self.__MANY:
                        # (note: doesn't matter for fixed)
                        return self.__Z_DATA_ERROR  # overflow of MANY
                    q = hn[0]
                    self.u[h] = q
                    hn[0] += z

                    # connect to last table, if there is one
                    if h != 0:
                        self.x[h] = i  # save pattern for backing up
                        self.r[0] = _sbyte(j)  # bits in this table
                        self.r[1] = _sbyte(l)  # bits to dump before this table
                        j = sharedutils.ur_shift(i, w - l)
                        self.r[2] = q - self.u[h - 1] - j  # offset to this table
                        dst = (self.u[h - 1] + j) * 3
                        for ci in range(3):  # connect to last table
                            hp[dst + ci] = self.r[ci]
                    else:
                        t[0] = q  # first table is returned result

                # set up table entry in r
                self.r[1] = _sbyte(k - w)
                if p >= n:
                    self.r[0] = 128 + 64  # out of values--invalid code
                elif v[p] < s:
                    self.r[0] = _sbyte(0 if v[p] < 256 else 32 + 64)  # 256 is end-of-block
                    self.r[2] = v[p]  # simple code is just the value
                    p += 1
                else:
                    self.r[0] = _sbyte(e[v[p] - s] + 16 + 64)  # non-simple--look up in lists
                    self.r[2] = d[v[p] - s]
                    p += 1

                # fill code-like entries with r
                f = 1 << (k - w)
                j = sharedutils.ur_shift(i, w)
                while j < z:
                    dst = (q + j) * 3
                    for ci in range(3):
                        hp[dst + ci] = self.r[ci]
                    j += f

                # backwards increment the k-bit code i
                j = 1 << (k - 1)
                while (i & j) != 0:
                    i ^= j
                    j = sharedutils.ur_shift(j, 1)
                i ^= j

                # backup over finished tables
                mask = (1 << w) - 1  # needed on HP, cc -O bug
                while (i & mask) != self.x[h]:
                    h -= 1  # don't need to update q
                    w -= l
                    mask = (1 << w) - 1
            k += 1

        # Return Z_BUF_ERROR if we were given an incomplete table
        if y != 0 and g != 1:
            return self.__Z_BUF_ERROR
        return self.__Z_OK

    def inflate_trees_bits(self, c: list[int], bb: list[int], tb: list[int], hp: list[int], z: ZlibCodec) -> int:
        self.init_work_area(19)
        self.hn[0] = 0
        result = self.huft_build(c, 0, 19, 19, None, None, tb, bb, hp, self.hn, self.v)

        if result == self.__Z_DATA_ERROR:
            z.message = "oversubscribed dynamic bit lengths tree"
        elif result == self.__Z_BUF_ERROR or bb[0] == 0:
            z.message = "incomplete dynamic bit lengths tree"
            result = self.__Z_DATA_ERROR
        return result

    def inflate_trees_dynamic(self, nl: int, nd: int, c: list[int], bl: list[int], bd: list[int], tl: list[int], td: list[int], hp: list[int], z: ZlibCodec) -> int:
        # build literal/length tree
        self.init_work_area(288)
        self.hn[0] = 0
        result = self.huft_build(c, 0, nl, 257, InfTree.cplens, InfTree.cplext, tl, bl, hp, self.hn, self.v)
        if result != self.__Z_OK or bl[0] == 0:
            if result == self.__Z_DATA_ERROR:
                z.message = "oversubscribed literal/length tree"
            elif result != self.__Z_MEM_ERROR:
                z.message = "incomplete literal/length tree"
                result = self.__Z_DATA_ERROR
            return result

        # build distance tree
        self.init_work_area(288)
        result = self.huft_build(c, nl, nd, 0, InfTree.cpdist, InfTree.cpdext, td, bd, hp, self.hn, self.v)

        if result != self.__Z_OK or (bd[0] == 0 and nl > 257):
            if result == self.__Z_DATA_ERROR:
                z.message = "oversubscribed distance tree"
            elif result == self.__Z_BUF_ERROR:
                z.message = "incomplete distance tree"
                result = self.__Z_DATA_ERROR
            elif result != self.__Z_MEM_ERROR:
                z.message = "empty distance tree with lengths"
                result = self.__Z_DATA_ERROR
            return result

        return self.__Z_OK

    @staticmethod
    def inflate_trees_fixed(bl: list[int], bd: list[int], tl: list[list[int]], td: list[list[int]], z: ZlibCodec) -> int:
        bl[0] = InfTree.fixed_bl
        bd[0] = InfTree.fixed_bd
        tl[0] = InfTree.fixed_tl
        td[0] = InfTree.fixed_td
        return InfTree.__Z_OK

    def init_work_area(self, vsize: int) -> None:
        if self.hn is None:
            self.hn = [0]
            self.v = [0] * vsize
            self.c = [0] * (self.BMAX + 1)
            self.r = [0] * 3
            self.u = [0] * self.BMAX
            self.x = [0] * (self.BMAX + 1)
        if len(self.v) < vsize:
            self.v = [0] * vsize
        for i in range(vsize):
            self.v[i] = 0
        for i in range(self.BMAX + 1):
            self.c[i] = 0
        for i in range(3):
            self.r[i] = 0
        for i in range(self.BMAX):
            self.u[i] = self.c[i]
        for i in range(self.BMAX + 1):
            self.x[i] = self.c[i]