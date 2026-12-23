from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation.zip.zlibconstants import WindowBitsMax, Z_BUF_ERROR, Z_NEED_DICT, Z_OK, Z_STREAM_END, Z_STREAM_ERROR
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.adler import adler_32
    from aspose.foundation.zip.blockstate import BlockState
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from aspose.foundation.zip.deflateflavor import DeflateFlavor
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.sharedutils import ur_shift
    from aspose.foundation.zip.zlibexception import ZlibException
else:
    adler_32 = _lazy_import(globals(), 'adler_32', 'aspose.foundation.zip.adler', 'adler_32')
    BlockState = _lazy_import(globals(), 'BlockState', 'aspose.foundation.zip.blockstate', 'BlockState')
    CompressionStrategy = _lazy_import(globals(), 'CompressionStrategy', 'aspose.foundation.zip.compressionstrategy', 'CompressionStrategy')
    DeflateFlavor = _lazy_import(globals(), 'DeflateFlavor', 'aspose.foundation.zip.deflateflavor', 'DeflateFlavor')
    FlushType = _lazy_import(globals(), 'FlushType', 'aspose.foundation.zip.flushtype', 'FlushType')
    ur_shift = _lazy_import(globals(), 'ur_shift', 'aspose.foundation.zip.sharedutils', 'ur_shift')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')

if TYPE_CHECKING:
    from aspose.foundation.zip.zlibcodec import ZlibCodec


def _short(value: int) -> int:
    value &= 0xFFFF
    return value - 0x10000 if value >= 0x8000 else value


class DeflateManager_partial_part_2:

    def deflate(self, flush: FlushType) -> int:
        from aspose.foundation.zip.deflatemanager import DeflateManager

        if (self._codec.output_buffer is None
                or (self._codec.input_buffer is None and self._codec.available_bytes_in != 0)
                or (self.status == DeflateManager._DeflateManager__FINISH_STATE
                    and flush != FlushType.Finish)):
            msg = DeflateManager._DeflateManager__error_message[Z_NEED_DICT - Z_STREAM_ERROR]
            self._codec.message = msg
            raise ZlibException(f"Something is fishy. [{msg}]")
        if self._codec.available_bytes_out == 0:
            msg = DeflateManager._DeflateManager__error_message[Z_NEED_DICT - Z_BUF_ERROR]
            self._codec.message = msg
            raise ZlibException("OutputBuffer is full (AvailableBytesOut == 0)")

        old_flush = self.last_flush
        self.last_flush = int(flush)

        # Write the zlib (rfc1950) header bytes
        if self.status == DeflateManager._DeflateManager__INIT_STATE:
            header = (DeflateManager._DeflateManager__Z_DEFLATED + ((self.w_bits - 8) << 4)) << 8
            level_flags = (((int(self.compressionLevel) - 1) & 0xFF)) >> 1

            if level_flags > 3:
                level_flags = 3
            header |= (level_flags << 6)
            if self.strstart != 0:
                header |= DeflateManager._DeflateManager__PRESET_DICT
            header += 31 - (header % 31)

            self.status = DeflateManager._DeflateManager__BUSY_STATE
            self.put_short_msb(header)

            # Save the adler32 of the preset dictionary:
            if self.strstart != 0:
                self.put_short_msb(ur_shift(self._codec._Adler32 & 0xFFFFFFFF, 16))
                self.put_short_msb(self._codec._Adler32 & 0xFFFF)
            self._codec._Adler32 = adler_32(0, None, 0, 0)

        # Flush as much pending output as possible
        if self.pendingCount != 0:
            self._codec.flush_pending()
            if self._codec.available_bytes_out == 0:
                # Since avail_out is 0, deflate will be called again with
                # more output space, but possibly with both pending and
                # avail_in equal to zero. There won't be anything to do,
                # but this is not an error situation so make sure we
                # return OK instead of BUF_ERROR at next call of deflate:
                self.last_flush = -1
                return Z_OK
        elif (self._codec.available_bytes_in == 0
              and int(flush) <= old_flush
              and flush != FlushType.Finish):
            return Z_OK

        # User must not provide more input after the first FINISH:
        if (self.status == DeflateManager._DeflateManager__FINISH_STATE
                and self._codec.available_bytes_in != 0):
            msg = DeflateManager._DeflateManager__error_message[Z_NEED_DICT - Z_BUF_ERROR]
            self._codec.message = msg
            raise ZlibException("status == FINISH_STATE && _codec.mAvailableBytesIn != 0")

        # Start a new block or continue the current one.
        if (self._codec.available_bytes_in != 0
                or self.lookahead != 0
                or (flush != FlushType.None_
                    and self.status != DeflateManager._DeflateManager__FINISH_STATE)):

            flavor = self._DeflateManager__deflate_method
            if flavor == DeflateFlavor.Store:
                bstate = self.deflate_none(flush)
            elif flavor == DeflateFlavor.Fast:
                bstate = self.deflate_fast(flush)
            else:
                bstate = self.deflate_slow(flush)

            if bstate == BlockState.FinishStarted or bstate == BlockState.FinishDone:
                self.status = DeflateManager._DeflateManager__FINISH_STATE
            if bstate == BlockState.NeedMore or bstate == BlockState.FinishStarted:
                if self._codec.available_bytes_out == 0:
                    self.last_flush = -1  # avoid BUF_ERROR next call, see above
                return Z_OK

            if bstate == BlockState.BlockDone:
                if flush == FlushType.Partial:
                    self.tr_align()
                else:
                    # FlushType.Full or FlushType.Sync
                    self.tr_stored_block(0, 0, False)
                    # For a full flush, this empty block will be recognized
                    # as a special marker by inflate_sync().
                    if flush == FlushType.Full:
                        # clear hash (forget the history)
                        for i in range(self.hash_size):
                            self.head[i] = 0
                self._codec.flush_pending()
                if self._codec.available_bytes_out == 0:
                    self.last_flush = -1  # avoid BUF_ERROR at next call, see above
                    return Z_OK

        if flush != FlushType.Finish:
            return Z_OK

        if (not self.want_rfc_1950_header_bytes
                or self._DeflateManager__rfc_1950_bytes_emitted):
            return Z_STREAM_END

        # Write the zlib trailer (adler32)
        self.put_short_msb(ur_shift(self._codec._Adler32 & 0xFFFFFFFF, 16))
        self.put_short_msb(self._codec._Adler32 & 0xFFFF)
        self._codec.flush_pending()

        # If avail_out is zero, the application will call deflate again
        # to flush the rest.

        self._DeflateManager__rfc_1950_bytes_emitted = True  # write the trailer only once!

        return Z_OK if self.pendingCount != 0 else Z_STREAM_END

    @overload
    def initialize(self, codec: ZlibCodec, level: CompressionLevel, /) -> int: ...
    @overload
    def initialize(self, codec: ZlibCodec, level: CompressionLevel, bits: int, /) -> int: ...
    @overload
    def initialize(self, codec: ZlibCodec, level: CompressionLevel, bits: int, compressionStrategy: CompressionStrategy, /) -> int: ...
    @overload
    def initialize(self, codec: ZlibCodec, level: CompressionLevel, windowBits: int, memLevel: int, strategy: CompressionStrategy, /) -> int: ...
    def initialize(self, codec: ZlibCodec, level: CompressionLevel, bits: int = ..., compressionStrategy: CompressionStrategy | int = ..., strategy: CompressionStrategy = ..., /) -> int:
        from aspose.foundation.zip.deflatemanager import DeflateManager

        if strategy is not ...:
            window_bits = bits
            mem_level = compressionStrategy
            strat = strategy
        elif compressionStrategy is not ...:
            window_bits = bits
            mem_level = DeflateManager._DeflateManager__MEM_LEVEL_DEFAULT
            strat = compressionStrategy
        elif bits is not ...:
            window_bits = bits
            mem_level = DeflateManager._DeflateManager__MEM_LEVEL_DEFAULT
            strat = CompressionStrategy.Default
        else:
            window_bits = WindowBitsMax
            mem_level = DeflateManager._DeflateManager__MEM_LEVEL_DEFAULT
            strat = CompressionStrategy.Default

        self._codec = codec
        self._codec.message = None

        # validation
        if window_bits < 9 or window_bits > 15:
            raise ZlibException("windowBits must be in the range 9..15.")

        mem_max = DeflateManager._DeflateManager__MEM_LEVEL_MAX
        if mem_level < 1 or mem_level > mem_max:
            raise ZlibException(f"memLevel must be in the range 1.. {mem_max}")

        codec.dstate = self

        self.w_bits = window_bits
        self.w_size = 1 << self.w_bits
        self.w_mask = self.w_size - 1

        self.hash_bits = mem_level + 7
        self.hash_size = 1 << self.hash_bits
        self.hash_mask = self.hash_size - 1
        self.hash_shift = (self.hash_bits + DeflateManager._DeflateManager__MIN_MATCH - 1) // DeflateManager._DeflateManager__MIN_MATCH

        self.window = [0] * (self.w_size * 2)
        self.prev = [0] * self.w_size
        self.head = [0] * self.hash_size

        # for memLevel==8, this will be 16384, 16k
        self.lit_bufsize = 1 << (mem_level + 6)

        # Use a single array as the buffer for data pending compression,
        # the output distance codes, and the output length codes (aka tree).
        self.pending = [0] * (self.lit_bufsize * 4)
        self._distanceOffset = self.lit_bufsize
        self._lengthOffset = (1 + 2) * self.lit_bufsize

        self.compressionLevel = level
        self.compressionStrategy = strat

        self.reset()
        return Z_OK

    def reset(self) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager

        self._codec.total_bytes_in = 0
        self._codec.total_bytes_out = 0
        self._codec.message = None

        self.pendingCount = 0
        self.nextPending = 0

        self._DeflateManager__rfc_1950_bytes_emitted = False

        if self.want_rfc_1950_header_bytes:
            self.status = DeflateManager._DeflateManager__INIT_STATE
        else:
            self.status = DeflateManager._DeflateManager__BUSY_STATE
        self._codec._Adler32 = adler_32(0, None, 0, 0)

        self.last_flush = int(FlushType.None_)

        self.initialize_tree_data()
        self.initialize_lazy_match()

    @property
    def want_rfc_1950_header_bytes(self) -> bool:
        return self._DeflateManager__want_rfc_1950_header_bytes

    @want_rfc_1950_header_bytes.setter
    def want_rfc_1950_header_bytes(self, value: bool) -> None:
        self._DeflateManager__want_rfc_1950_header_bytes = value

    def initialize_tree_data(self) -> None:
        from aspose.foundation.zip.statictree import StaticTree

        self.l_desc.dyn_tree = self.dyn_ltree
        self.l_desc.stat_desc = StaticTree.static_l_desc

        self.d_desc.dyn_tree = self.dyn_dtree
        self.d_desc.stat_desc = StaticTree.static_d_desc

        self.bl_desc.dyn_tree = self.bl_tree
        self.bl_desc.stat_desc = StaticTree.static_bl_desc

        self.bi_buf = 0
        self.bi_valid = 0
        self.last_eob_len = 8  # enough lookahead for inflate

        # Initialize the first block of the first file:
        self.initialize_blocks()

    @staticmethod
    def is_smaller(tree: list[int], n: int, m: int, depth: list[int]) -> bool:
        tn2 = tree[n * 2]
        tm2 = tree[m * 2]
        return tn2 < tm2 or (tn2 == tm2 and depth[n] <= depth[m])

    def tr_align(self) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        from aspose.foundation.zip.statictree import StaticTree

        self.send_bits(DeflateManager._DeflateManager__STATIC_TREES << 1, 3)
        self.send_code(DeflateManager._DeflateManager__END_BLOCK, StaticTree.static_ltree)

        self.bi_flush()

        # Of the 10 bits for the empty block, we have already sent
        # (10 - bi_valid) bits. The lookahead for the last real code (before
        # the EOB of the previous block) was thus at least one plus the length
        # of the EOB plus what we have just sent of the empty static block.
        if 1 + self.last_eob_len + 10 - self.bi_valid < 9:
            self.send_bits(DeflateManager._DeflateManager__STATIC_TREES << 1, 3)
            self.send_code(DeflateManager._DeflateManager__END_BLOCK, StaticTree.static_ltree)
            self.bi_flush()
        self.last_eob_len = 7

    def tr_flush_block(self, buf: int, stored_len: int, eof: bool) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        from aspose.foundation.zip.statictree import StaticTree

        max_blindex = 0  # index of last bit length code of non zero freq

        # Build the Huffman trees unless a stored block is forced
        if self.compressionLevel > 0:
            # Check if the file is ascii or binary
            if self.data_type == DeflateManager._DeflateManager__Z_UNKNOWN:
                self.set_data_type()

            # Construct the literal and distance trees
            self.l_desc.build_tree(self)

            self.d_desc.build_tree(self)

            # Build the bit length tree for the above two trees, and get the index
            # in bl_order of the last bit length code to send.
            max_blindex = self.build_bl_tree()

            # Determine the best encoding. Compute first the block length in bytes
            opt_lenb = ur_shift(self.opt_len + 3 + 7, 3)
            static_lenb = ur_shift(self.static_len + 3 + 7, 3)

            if static_lenb <= opt_lenb:
                opt_lenb = static_lenb
        else:
            opt_lenb = static_lenb = stored_len + 5  # force a stored block

        if stored_len + 4 <= opt_lenb and buf != -1:
            # 4: two words for the lengths
            self.tr_stored_block(buf, stored_len, eof)
        elif static_lenb == opt_lenb:
            self.send_bits((DeflateManager._DeflateManager__STATIC_TREES << 1) + (1 if eof else 0), 3)
            self.send_compressed_block(StaticTree.static_ltree, StaticTree.static_dtree)
        else:
            self.send_bits((DeflateManager._DeflateManager__DYN_TREES << 1) + (1 if eof else 0), 3)
            self.send_all_trees(self.l_desc.max_code + 1, self.d_desc.max_code + 1, max_blindex + 1)
            self.send_compressed_block(self.dyn_ltree, self.dyn_dtree)

        self.initialize_blocks()

        if eof:
            self.bi_windup()

    def tr_stored_block(self, buf: int, stored_len: int, eof: bool) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager

        self.send_bits((DeflateManager._DeflateManager__STORED_BLOCK << 1) + (1 if eof else 0), 3)  # send block type
        self.copy_block(buf, stored_len, True)  # with header

    def bi_flush(self) -> None:
        if self.bi_valid == 16:
            self.put_short(self.bi_buf)
            self.bi_buf = 0
            self.bi_valid = 0
        elif self.bi_valid >= 8:
            self.put_byte(self.bi_buf & 0xFF)
            self.bi_buf = _short(ur_shift(self.bi_buf & 0xFFFFFFFF, 8))
            self.bi_valid -= 8

    def bi_windup(self) -> None:
        if self.bi_valid > 8:
            self.put_short(self.bi_buf)
        elif self.bi_valid > 0:
            self.put_byte(self.bi_buf & 0xFF)
        self.bi_buf = 0
        self.bi_valid = 0

    def copy_block(self, buf: int, len: int, header: bool) -> None:
        self.bi_windup()  # align on byte boundary
        self.last_eob_len = 8  # enough lookahead for inflate

        if header:
            self.put_short(_short(len))
            self.put_short(_short(~len))

        self.put_byte(self.window, buf, len)

    def pqdownheap(self, tree: list[int], k: int) -> None:
        v = self.heap[k]
        j = k << 1  # left son of k
        while j <= self.heap_len:
            # Set j to the smallest of the two sons:
            if j < self.heap_len and self.is_smaller(tree, self.heap[j + 1], self.heap[j], self.depth):
                j += 1
            # Exit if v is smaller than both sons
            if self.is_smaller(tree, v, self.heap[j], self.depth):
                break

            # Exchange v with the smallest son
            self.heap[k] = self.heap[j]
            k = j
            # And continue down the tree, setting j to the left son of k
            j <<= 1
        self.heap[k] = v

    def put_short_msb(self, b: int) -> None:
        self.put_byte((b >> 8) & 0xFF)
        self.put_byte(b & 0xFF)

    @overload
    def put_byte(self, p: list[int], start: int, len: int, /) -> None: ...
    @overload
    def put_byte(self, c: int, /) -> None: ...
    def put_byte(self, p: list[int] | int, start: int = ..., len: int = ..., /) -> None:
        if isinstance(p, int):
            self.pending[self.pendingCount] = p & 0xFF
            self.pendingCount += 1
        else:
            n = len
            for i in range(n):
                self.pending[self.pendingCount + i] = p[start + i]
            self.pendingCount += n

    def put_short(self, w: int) -> None:
        self.put_byte(w & 0xFF)
        self.put_byte(((w & 0xFFFFFFFF) >> 8) & 0xFF)

    def send_all_trees(self, lcodes: int, dcodes: int, blcodes: int) -> None:
        from aspose.foundation.zip.tree import Tree

        self.send_bits(lcodes - 257, 5)  # not +255 as stated in appnote.txt
        self.send_bits(dcodes - 1, 5)
        self.send_bits(blcodes - 4, 4)  # not -3 as stated in appnote.txt
        for rank in range(blcodes):
            self.send_bits(self.bl_tree[Tree.bl_order[rank] * 2 + 1], 3)
        self.send_tree(self.dyn_ltree, lcodes - 1)  # literal tree
        self.send_tree(self.dyn_dtree, dcodes - 1)  # distance tree

    def send_bits(self, value: int, length: int) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager

        buf_size = DeflateManager._DeflateManager__buf_size
        ln = length
        if self.bi_valid > buf_size - ln:
            self.bi_buf = _short((self.bi_buf & 0xFFFF) | ((value << self.bi_valid) & 0xFFFF))
            self.put_short(self.bi_buf)
            self.bi_buf = _short(ur_shift(value & 0xFFFFFFFF, buf_size - self.bi_valid))
            self.bi_valid += ln - buf_size
        else:
            self.bi_buf = _short((self.bi_buf & 0xFFFF) | ((value << self.bi_valid) & 0xFFFF))
            self.bi_valid += ln

    def send_code(self, c: int, tree: list[int]) -> None:
        c2 = c * 2
        self.send_bits(tree[c2] & 0xFFFF, tree[c2 + 1] & 0xFFFF)

    def send_compressed_block(self, ltree: list[int], dtree: list[int]) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        from aspose.foundation.zip.tree import Tree

        lx = 0  # running index in l_buf
        if self.last_lit != 0:
            while True:
                ix = self._distanceOffset + lx * 2
                distance = ((self.pending[ix] << 8) & 0xFF00) | (self.pending[ix + 1] & 0xFF)
                lc = self.pending[self._lengthOffset + lx] & 0xFF
                lx += 1

                if distance == 0:
                    self.send_code(lc, ltree)  # send a literal byte
                else:
                    # literal or match pair
                    # Here, lc is the match length - MIN_MATCH
                    code = Tree.LengthCode[lc]

                    # send the length code
                    self.send_code(code + DeflateManager._DeflateManager__LITERALS + 1, ltree)
                    extra = Tree.ExtraLengthBits[code]
                    if extra != 0:
                        # send the extra length bits
                        lc -= Tree.LengthBase[code]
                        self.send_bits(lc, extra)
                    distance -= 1  # dist is now the match distance - 1
                    code = Tree.distance_code(distance)

                    # send the distance code
                    self.send_code(code, dtree)

                    extra = Tree.ExtraDistanceBits[code]
                    if extra != 0:
                        # send the extra distance bits
                        distance -= Tree.DistanceBase[code]
                        self.send_bits(distance, extra)

                if not (lx < self.last_lit):
                    break

        self.send_code(DeflateManager._DeflateManager__END_BLOCK, ltree)
        self.last_eob_len = ltree[DeflateManager._DeflateManager__END_BLOCK * 2 + 1]

    def send_tree(self, tree: list[int], max_code: int) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager

        prevlen = -1  # last emitted length
        nextlen = tree[0 * 2 + 1]  # length of next code
        count = 0  # repeat count of the current code
        max_count = 7  # max repeat count
        min_count = 4  # min repeat count

        if nextlen == 0:
            max_count = 138
            min_count = 3

        for n in range(max_code + 1):
            curlen = nextlen  # length of current code
            nextlen = tree[(n + 1) * 2 + 1]
            count += 1
            if count < max_count and curlen == nextlen:
                continue
            elif count < min_count:
                while True:
                    self.send_code(curlen, self.bl_tree)
                    count -= 1
                    if count == 0:
                        break
            elif curlen != 0:
                if curlen != prevlen:
                    self.send_code(curlen, self.bl_tree)
                    count -= 1
                self.send_code(DeflateManager._DeflateManager__REP_3_6, self.bl_tree)
                self.send_bits(count - 3, 2)
            elif count <= 10:
                self.send_code(DeflateManager._DeflateManager__REPZ_3_10, self.bl_tree)
                self.send_bits(count - 3, 3)
            else:
                self.send_code(DeflateManager._DeflateManager__REPZ_11_138, self.bl_tree)
                self.send_bits(count - 11, 7)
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