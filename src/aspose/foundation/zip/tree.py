from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import sharedutils
else:
    sharedutils = _lazy_import(globals(), 'sharedutils', 'aspose.foundation.zip', 'sharedutils')

if TYPE_CHECKING:
    from aspose.foundation.zip.deflatemanager import DeflateManager
    from aspose.foundation.zip.statictree import StaticTree


def _to_short(x: int) -> int:
    return ((x + 0x8000) & 0xFFFF) - 0x8000


def _to_sbyte(x: int) -> int:
    return ((x + 0x80) & 0xFF) - 0x80


def _to_byte(x: int) -> int:
    return x & 0xFF


def _to_int(x: int) -> int:
    return ((x + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class Tree:
    __MAX_BITS: int = 15
    __LITERALS: int = 256
    __LENGTH_CODES: int = 29
    __L_CODES: int = (__LITERALS + 1 + __LENGTH_CODES)
    __HEAP_SIZE: int = (2 * __L_CODES + 1)
    ExtraLengthBits: list[int] = [0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 5, 5, 0]
    ExtraDistanceBits: list[int] = [
    0, 0, 0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6, 7, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 13,
    13,
]
    extra_blbits: list[int] = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 3, 7]
    bl_order: list[int] = [16, 17, 18, 0, 8, 7, 9, 6, 10, 5, 11, 4, 12, 3, 13, 2, 14, 1, 15]
    Buf_size: int = 8 * 2
    __dist_code: list[int] = [
    0, 1, 2, 3, 4, 4, 5, 5, 6, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 8, 8, 8, 8, 9, 9, 9, 9, 9, 9, 9, 9,
    10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 11, 11, 11, 11, 11, 11, 11, 11,
    11, 11, 11, 11, 11, 11, 11, 11, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12,
    12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 13, 13, 13, 13, 13, 13, 13, 13,
    13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13,
    14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14,
    14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14,
    14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 14, 15, 15, 15, 15, 15, 15, 15, 15,
    15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15,
    15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15, 15,
    15, 15, 15, 15, 15, 15, 15, 15, 0, 0, 16, 17, 18, 18, 19, 19, 20, 20, 20, 20, 21, 21, 21, 21,
    22, 22, 22, 22, 22, 22, 22, 22, 23, 23, 23, 23, 23, 23, 23, 23, 24, 24, 24, 24, 24, 24, 24, 24,
    24, 24, 24, 24, 24, 24, 24, 24, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25,
    26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26,
    26, 26, 26, 26, 26, 26, 26, 26, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27,
    27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 28, 28, 28, 28, 28, 28, 28, 28,
    28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28,
    28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28, 28,
    28, 28, 28, 28, 28, 28, 28, 28, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29,
    29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29,
    29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29, 29,
]
    LengthCode: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 9, 9, 10, 10, 11, 11, 12, 12, 12, 12, 13, 13, 13, 13, 14, 14, 14,
    14, 15, 15, 15, 15, 16, 16, 16, 16, 16, 16, 16, 16, 17, 17, 17, 17, 17, 17, 17, 17, 18, 18, 18,
    18, 18, 18, 18, 18, 19, 19, 19, 19, 19, 19, 19, 19, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20, 20,
    20, 20, 20, 20, 20, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 22, 22, 22,
    22, 22, 22, 22, 22, 22, 22, 22, 22, 22, 22, 22, 22, 23, 23, 23, 23, 23, 23, 23, 23, 23, 23, 23,
    23, 23, 23, 23, 23, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24,
    24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 24, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25,
    25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 25, 26, 26, 26,
    26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26, 26,
    26, 26, 26, 26, 26, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27,
    27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 27, 28,
]
    LengthBase: list[int] = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16, 20, 24, 28, 32, 40, 48, 56, 64, 80, 96, 112, 128,
    160, 192, 224, 0,
]
    DistanceBase: list[int] = [
    0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024, 1536, 2048,
    3072, 4096, 6144, 8192, 12288, 16384, 24576,
]

    def __init__(self) -> None:
        self.dyn_tree: list[int] = []
        self.max_code: int = 0
        self.stat_desc: "StaticTree" = None

    def build_tree(self, s: "DeflateManager") -> None:
        tree = self.dyn_tree
        stree = self.stat_desc.static_tree
        elems = self.stat_desc.elems
        maxCode = -1
        s.heap_len = 0
        s.heap_max = Tree.__HEAP_SIZE

        for n in range(elems):
            if tree[n * 2] != 0:
                s.heap_len += 1
                s.heap[s.heap_len] = n
                maxCode = n
                s.depth[n] = 0
            else:
                tree[n * 2 + 1] = 0

        while s.heap_len < 2:
            s.heap_len += 1
            if maxCode < 2:
                maxCode += 1
                node = maxCode
            else:
                node = 0
            s.heap[s.heap_len] = node
            tree[node * 2] = 1
            s.depth[node] = 0
            s.opt_len -= 1
            if stree is not None:
                s.static_len -= stree[node * 2 + 1]
        self.max_code = maxCode

        for n in range(s.heap_len // 2, 0, -1):
            s.pqdownheap(tree, n)

        node = elems
        while True:
            n = s.heap[1]
            s.heap[1] = s.heap[s.heap_len]
            s.heap_len -= 1
            s.pqdownheap(tree, 1)
            m = s.heap[1]

            s.heap_max -= 1
            s.heap[s.heap_max] = n
            s.heap_max -= 1
            s.heap[s.heap_max] = m

            tree[node * 2] = _to_short(tree[n * 2] + tree[m * 2])
            s.depth[node] = _to_sbyte(max(_to_byte(s.depth[n]), _to_byte(s.depth[m])) + 1)
            tree[n * 2 + 1] = _to_short(node)
            tree[m * 2 + 1] = _to_short(node)

            s.heap[1] = node
            node += 1
            s.pqdownheap(tree, 1)
            if s.heap_len < 2:
                break

        s.heap_max -= 1
        s.heap[s.heap_max] = s.heap[1]

        self.gen_bitlen(s)
        Tree.gen_codes(tree, maxCode, s.bl_count)

    @staticmethod
    def distance_code(dist: int) -> int:
        if dist < 256:
            index = dist
        else:
            index = 256 + sharedutils.ur_shift(dist, 7)
        if not (0 <= index < len(Tree.__dist_code)):
            from dotnet.exceptions import IndexOutOfRangeException
            raise IndexOutOfRangeException()
        return Tree.__dist_code[index]

    @staticmethod
    def bi_reverse(code: int, len: int) -> int:
        res = 0
        while True:
            res |= code & 1
            code = sharedutils.ur_shift(code, 1)
            res <<= 1
            len -= 1
            if not (len > 0):
                break
        return sharedutils.ur_shift(res, 1)

    def gen_bitlen(self, s: "DeflateManager") -> None:
        tree = self.dyn_tree
        stree = self.stat_desc.static_tree
        extra = self.stat_desc.extra_bits
        base_renamed = self.stat_desc.extra_base
        max_length = self.stat_desc.max_length
        overflow = 0

        for bits in range(Tree.__MAX_BITS + 1):
            s.bl_count[bits] = 0

        tree[s.heap[s.heap_max] * 2 + 1] = 0

        h = s.heap_max + 1
        while h < Tree.__HEAP_SIZE:
            n = s.heap[h]
            bits = tree[tree[n * 2 + 1] * 2 + 1] + 1
            if bits > max_length:
                bits = max_length
                overflow += 1
            tree[n * 2 + 1] = _to_short(bits)

            if n > self.max_code:
                h += 1
                continue

            s.bl_count[bits] += 1
            xbits = 0
            if n >= base_renamed:
                xbits = extra[n - base_renamed]
            f = tree[n * 2]
            s.opt_len += f * (bits + xbits)
            if stree is not None:
                s.static_len += f * (stree[n * 2 + 1] + xbits)
            h += 1

        if overflow == 0:
            return

        while True:
            bits = max_length - 1
            while s.bl_count[bits] == 0:
                bits -= 1
            s.bl_count[bits] -= 1
            s.bl_count[bits + 1] = _to_short(s.bl_count[bits + 1] + 2)
            s.bl_count[max_length] -= 1
            overflow -= 2
            if overflow <= 0:
                break

        bits = max_length
        while bits != 0:
            n = s.bl_count[bits]
            while n != 0:
                h -= 1
                m = s.heap[h]
                if m > self.max_code:
                    continue
                if tree[m * 2 + 1] != bits:
                    s.opt_len = _to_int(s.opt_len + (bits - tree[m * 2 + 1]) * tree[m * 2])
                    tree[m * 2 + 1] = _to_short(bits)
                n -= 1
            bits -= 1

    @staticmethod
    def gen_codes(tree: list[int], max_code: int, bl_count: list[int]) -> None:
        next_code = [0] * (Tree.__MAX_BITS + 1)
        code = 0

        for bits in range(1, Tree.__MAX_BITS + 1):
            code = _to_short((code + bl_count[bits - 1]) << 1)
            next_code[bits] = code

        for n in range(max_code + 1):
            ln = tree[n * 2 + 1]
            if ln == 0:
                continue
            v = next_code[ln]
            next_code[ln] = _to_short(v + 1)
            tree[n * 2] = _to_short(Tree.bi_reverse(v, ln))