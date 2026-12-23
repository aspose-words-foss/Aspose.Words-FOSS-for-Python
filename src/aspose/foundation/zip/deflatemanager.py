from __future__ import annotations
from aspose.foundation.zip.deflatemanager_partial_part_1 import DeflateManager_partial_part_1
from aspose.foundation.zip.deflatemanager_partial_part_2 import DeflateManager_partial_part_2
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.deflateflavor import DeflateFlavor
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from aspose.foundation.zip.tree import Tree
    from aspose.foundation.zip import sharedutils
else:
    DeflateFlavor = _lazy_import(globals(), 'DeflateFlavor', 'aspose.foundation.zip.deflateflavor', 'DeflateFlavor')
    CompressionLevel = _lazy_import(globals(), 'CompressionLevel', 'aspose.foundation.zip.compressionlevel', 'CompressionLevel')
    CompressionStrategy = _lazy_import(globals(), 'CompressionStrategy', 'aspose.foundation.zip.compressionstrategy', 'CompressionStrategy')
    Tree = _lazy_import(globals(), 'Tree', 'aspose.foundation.zip.tree', 'Tree')
    sharedutils = _lazy_import(globals(), 'sharedutils', 'aspose.foundation.zip', 'sharedutils')


class DeflateManager(DeflateManager_partial_part_1, DeflateManager_partial_part_2):
    __MEM_LEVEL_MAX: int = 9
    __MEM_LEVEL_DEFAULT: int = 8
    __error_message: list[str] = [
    'need dictionary', 'stream end', '', 'file error', 'stream error', 'data error',
    'insufficient memory', 'buffer error', 'incompatible version', '',
]
    __PRESET_DICT: int = 0x20
    __INIT_STATE: int = 42
    __BUSY_STATE: int = 113
    __FINISH_STATE: int = 666
    __Z_DEFLATED: int = 8
    __STORED_BLOCK: int = 0
    __STATIC_TREES: int = 1
    __DYN_TREES: int = 2
    __Z_BINARY: int = 0
    __Z_ASCII: int = 1
    __Z_UNKNOWN: int = 2
    __buf_size: int = 8 * 2
    __REP_3_6: int = 16
    __REPZ_3_10: int = 17
    __REPZ_11_138: int = 18
    __MIN_MATCH: int = 3
    __MAX_MATCH: int = 258
    __MIN_LOOKAHEAD: int = (__MAX_MATCH + __MIN_MATCH + 1)
    __MAX_BITS: int = 15
    __D_CODES: int = 30
    __BL_CODES: int = 19
    __LENGTH_CODES: int = 29
    __LITERALS: int = 256
    __L_CODES: int = (__LITERALS + 1 + __LENGTH_CODES)
    __HEAP_SIZE: int = (2 * __L_CODES + 1)
    __END_BLOCK: int = 256

    def __init__(self) -> None:
        self._codec: "ZlibCodec" = None
        self.status: int = 0
        self.pending: list[int] = []
        self.nextPending: int = 0
        self.pendingCount: int = 0
        self.data_type: int = 0
        self.last_flush: int = 0
        self.w_size: int = 0
        self.w_bits: int = 0
        self.w_mask: int = 0
        self.window: list[int] = []
        self.window_size: int = 0
        self.prev: list[int] = []
        self.head: list[int] = []
        self.ins_h: int = 0
        self.hash_size: int = 0
        self.hash_bits: int = 0
        self.hash_mask: int = 0
        self.hash_shift: int = 0
        self.block_start: int = 0
        self.config: "DeflateManager.Config" = None
        self.match_length: int = 0
        self.prev_match: int = 0
        self.match_available: int = 0
        self.strstart: int = 0
        self.match_start: int = 0
        self.lookahead: int = 0
        self.prev_length: int = 0
        self.compressionLevel: CompressionLevel = CompressionLevel(0)
        self.compressionStrategy: CompressionStrategy = CompressionStrategy(0)
        self.dyn_ltree: list[int] = [0] * (self.__HEAP_SIZE * 2)
        self.dyn_dtree: list[int] = [0] * ((2 * self.__D_CODES + 1) * 2)
        self.bl_tree: list[int] = [0] * ((2 * self.__BL_CODES + 1) * 2)
        self.l_desc: Tree = Tree()
        self.d_desc: Tree = Tree()
        self.bl_desc: Tree = Tree()
        self.bl_count: list[int] = [0] * (self.__MAX_BITS + 1)
        self.heap: list[int] = [0] * (2 * self.__L_CODES + 1)
        self.heap_len: int = 0
        self.heap_max: int = 0
        self.depth: list[int] = [0] * (2 * self.__L_CODES + 1)
        self._lengthOffset: int = 0
        self.lit_bufsize: int = 0
        self.last_lit: int = 0
        self._distanceOffset: int = 0
        self.opt_len: int = 0
        self.static_len: int = 0
        self.matches: int = 0
        self.last_eob_len: int = 0
        self.bi_buf: int = 0
        self.bi_valid: int = 0
        self.__deflate_method: DeflateFlavor = DeflateFlavor.Store
        self.__rfc_1950_bytes_emitted: bool = False
        self.__want_rfc_1950_header_bytes: bool = True

    def initialize_blocks(self) -> None:
        for i in range(self.__L_CODES):
            self.dyn_ltree[i * 2] = 0
        for i in range(self.__D_CODES):
            self.dyn_dtree[i * 2] = 0
        for i in range(self.__BL_CODES):
            self.bl_tree[i * 2] = 0

        self.dyn_ltree[self.__END_BLOCK * 2] = 1
        self.opt_len = 0
        self.static_len = 0
        self.last_lit = 0
        self.matches = 0

    def tr_tally(self, dist: int, lc: int) -> bool:
        self.pending[self._distanceOffset + self.last_lit * 2] = sharedutils.ur_shift(dist, 8) & 0xFF
        self.pending[self._distanceOffset + self.last_lit * 2 + 1] = dist & 0xFF
        self.pending[self._lengthOffset + self.last_lit] = lc & 0xFF
        self.last_lit += 1

        if dist == 0:
            self.dyn_ltree[lc * 2] += 1
        else:
            self.matches += 1
            dist -= 1
            self.dyn_ltree[(Tree.LengthCode[lc] + self.__LITERALS + 1) * 2] += 1
            self.dyn_dtree[Tree.distance_code(dist) * 2] += 1

        if (self.last_lit & 0x1fff) == 0 and int(self.compressionLevel) > 2:
            out_length = self.last_lit * 8
            in_length = self.strstart - self.block_start
            for dcode in range(self.__D_CODES):
                out_length = ((out_length + self.dyn_dtree[dcode * 2] * (5 + Tree.ExtraDistanceBits[dcode]) + 2**31) & 0xFFFFFFFF) - 2**31
            out_length = sharedutils.ur_shift(out_length, 3)
            in_half = (in_length // 2) if in_length >= 0 else -((-in_length) // 2)
            if self.matches < self.last_lit // 2 and out_length < in_half:
                return True

        return (self.last_lit == self.lit_bufsize - 1) or (self.last_lit == self.lit_bufsize)

    def build_bl_tree(self) -> int:
        self.scan_tree(self.dyn_ltree, self.l_desc.max_code)
        self.scan_tree(self.dyn_dtree, self.d_desc.max_code)

        self.bl_desc.build_tree(self)

        max_blindex = self.__BL_CODES - 1
        while max_blindex >= 3:
            if self.bl_tree[Tree.bl_order[max_blindex] * 2 + 1] != 0:
                break
            max_blindex -= 1

        self.opt_len += 3 * (max_blindex + 1) + 5 + 5 + 4

        return max_blindex

    def scan_tree(self, tree: list[int], max_code: int) -> None:
        prevlen = -1
        nextlen = tree[0 * 2 + 1]
        count = 0
        max_count = 7
        min_count = 4

        if nextlen == 0:
            max_count = 138
            min_count = 3
        tree[(max_code + 1) * 2 + 1] = 0x7fff

        for n in range(max_code + 1):
            curlen = nextlen
            nextlen = tree[(n + 1) * 2 + 1]
            count += 1
            if count < max_count and curlen == nextlen:
                continue
            elif count < min_count:
                self.bl_tree[curlen * 2] = ((self.bl_tree[curlen * 2] + count + 2**15) & 0xFFFF) - 2**15
            elif curlen != 0:
                if curlen != prevlen:
                    self.bl_tree[curlen * 2] += 1
                self.bl_tree[self.__REP_3_6 * 2] += 1
            elif count <= 10:
                self.bl_tree[self.__REPZ_3_10 * 2] += 1
            else:
                self.bl_tree[self.__REPZ_11_138 * 2] += 1
            count = 0
            prevlen = curlen
            if nextlen == 0:
                max_count = 138
                min_count = 3
            elif curlen == nextlen:
                max_count = 6
                min_count = 3
            else:
                max_count = 7
                min_count = 4

    def set_data_type(self) -> None:
        n = 0
        ascii_freq = 0
        bin_freq = 0
        while n < 7:
            bin_freq += self.dyn_ltree[n * 2]
            n += 1
        while n < 128:
            ascii_freq += self.dyn_ltree[n * 2]
            n += 1
        while n < self.__LITERALS:
            bin_freq += self.dyn_ltree[n * 2]
            n += 1
        self.data_type = self.__Z_BINARY if bin_freq > sharedutils.ur_shift(ascii_freq, 2) else self.__Z_ASCII

    class Config:
        __table: "list[DeflateManager.Config]" = None

        def __init__(self, goodLength: int, maxLazy: int, niceLength: int, maxChainLength: int, flavor: DeflateFlavor) -> None:
            self.GoodLength: int = goodLength
            self.MaxLazy: int = maxLazy
            self.NiceLength: int = niceLength
            self.MaxChainLength: int = maxChainLength
            self.Flavor: DeflateFlavor = flavor

        @classmethod
        def _static_init(cls) -> None:
            cls.__table = [
                cls(0, 0, 0, 0, DeflateFlavor.Store),
                cls(4, 4, 8, 4, DeflateFlavor.Fast),
                cls(4, 5, 16, 8, DeflateFlavor.Fast),
                cls(4, 6, 32, 32, DeflateFlavor.Fast),
                cls(4, 4, 16, 16, DeflateFlavor.Slow),
                cls(8, 16, 32, 32, DeflateFlavor.Slow),
                cls(8, 16, 128, 128, DeflateFlavor.Slow),
                cls(8, 32, 128, 256, DeflateFlavor.Slow),
                cls(32, 128, 258, 1024, DeflateFlavor.Slow),
                cls(32, 258, 258, 4096, DeflateFlavor.Slow),
            ]

        @staticmethod
        def lookup(level: CompressionLevel) -> "DeflateManager.Config":
            return DeflateManager.Config.__table[int(level)]


DeflateManager.Config._static_init()