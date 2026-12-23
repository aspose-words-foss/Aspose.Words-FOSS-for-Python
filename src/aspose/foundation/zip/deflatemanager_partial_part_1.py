from __future__ import annotations
from aspose.foundation.zip.zlibconstants import Z_OK, Z_STREAM_ERROR, Z_DATA_ERROR
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip.adler import adler_32
    from aspose.foundation.zip.blockstate import BlockState
    from aspose.foundation.zip.compressionlevel import CompressionLevel
    from aspose.foundation.zip.compressionstrategy import CompressionStrategy
    from aspose.foundation.zip.flushtype import FlushType
    from aspose.foundation.zip.zlibexception import ZlibException
else:
    adler_32 = _lazy_import(globals(), 'adler_32', 'aspose.foundation.zip.adler', 'adler_32')
    BlockState = _lazy_import(globals(), 'BlockState', 'aspose.foundation.zip.blockstate', 'BlockState')
    CompressionStrategy = _lazy_import(globals(), 'CompressionStrategy', 'aspose.foundation.zip.compressionstrategy', 'CompressionStrategy')
    FlushType = _lazy_import(globals(), 'FlushType', 'aspose.foundation.zip.flushtype', 'FlushType')
    ZlibException = _lazy_import(globals(), 'ZlibException', 'aspose.foundation.zip.zlibexception', 'ZlibException')


def _to_short(value: int) -> int:
    return ((value + 0x8000) & 0xFFFF) - 0x8000


class DeflateManager_partial_part_1:

    def deflate_fast(self, flush: FlushType) -> BlockState:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_LOOKAHEAD = DeflateManager._DeflateManager__MIN_LOOKAHEAD
        _MIN_MATCH = DeflateManager._DeflateManager__MIN_MATCH

        hash_head = 0
        bflush = False

        while True:
            if self.lookahead < _MIN_LOOKAHEAD:
                self.fill_window()
                if self.lookahead < _MIN_LOOKAHEAD and flush == FlushType.None_:
                    return BlockState.NeedMore
                if self.lookahead == 0:
                    break

            if self.lookahead >= _MIN_MATCH:
                self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[self.strstart + (_MIN_MATCH - 1)] & 0xff)) & self.hash_mask
                hash_head = self.head[self.ins_h] & 0xffff
                self.prev[self.strstart & self.w_mask] = self.head[self.ins_h]
                self.head[self.ins_h] = _to_short(self.strstart)

            if hash_head != 0 and ((self.strstart - hash_head) & 0xffff) <= self.w_size - _MIN_LOOKAHEAD:
                if self.compressionStrategy != CompressionStrategy.HuffmanOnly:
                    self.match_length = self.longest_match(hash_head)

            if self.match_length >= _MIN_MATCH:
                bflush = self.tr_tally(self.strstart - self.match_start, self.match_length - _MIN_MATCH)
                self.lookahead -= self.match_length

                if self.match_length <= self.config.MaxLazy and self.lookahead >= _MIN_MATCH:
                    self.match_length -= 1
                    while True:
                        self.strstart += 1
                        self.ins_h = ((self.ins_h << self.hash_shift) ^ (self.window[self.strstart + (_MIN_MATCH - 1)] & 0xff)) & self.hash_mask
                        hash_head = self.head[self.ins_h] & 0xffff
                        self.prev[self.strstart & self.w_mask] = self.head[self.ins_h]
                        self.head[self.ins_h] = _to_short(self.strstart)
                        self.match_length -= 1
                        if self.match_length == 0:
                            break
                    self.strstart += 1
                else:
                    self.strstart += self.match_length
                    self.match_length = 0
                    self.ins_h = self.window[self.strstart] & 0xff
                    self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[self.strstart + 1] & 0xff)) & self.hash_mask
            else:
                bflush = self.tr_tally(0, self.window[self.strstart] & 0xff)
                self.lookahead -= 1
                self.strstart += 1

            if bflush:
                self.flush_block_only(False)
                if self._codec.available_bytes_out == 0:
                    return BlockState.NeedMore

        self.flush_block_only(flush == FlushType.Finish)
        if self._codec.available_bytes_out == 0:
            if flush == FlushType.Finish:
                return BlockState.FinishStarted
            return BlockState.NeedMore
        return BlockState.FinishDone if flush == FlushType.Finish else BlockState.BlockDone

    def deflate_none(self, flush: FlushType) -> BlockState:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_LOOKAHEAD = DeflateManager._DeflateManager__MIN_LOOKAHEAD

        max_block_size = 0xffff
        if max_block_size > len(self.pending) - 5:
            max_block_size = len(self.pending) - 5

        while True:
            if self.lookahead <= 1:
                self.fill_window()
                if self.lookahead == 0 and flush == FlushType.None_:
                    return BlockState.NeedMore
                if self.lookahead == 0:
                    break

            self.strstart += self.lookahead
            self.lookahead = 0

            max_start = self.block_start + max_block_size
            if self.strstart == 0 or self.strstart >= max_start:
                self.lookahead = self.strstart - max_start
                self.strstart = max_start

                self.flush_block_only(False)
                if self._codec.available_bytes_out == 0:
                    return BlockState.NeedMore

            if self.strstart - self.block_start >= self.w_size - _MIN_LOOKAHEAD:
                self.flush_block_only(False)
                if self._codec.available_bytes_out == 0:
                    return BlockState.NeedMore

        self.flush_block_only(flush == FlushType.Finish)
        if self._codec.available_bytes_out == 0:
            return BlockState.FinishStarted if flush == FlushType.Finish else BlockState.NeedMore

        return BlockState.FinishDone if flush == FlushType.Finish else BlockState.BlockDone

    def deflate_slow(self, flush: FlushType) -> BlockState:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_LOOKAHEAD = DeflateManager._DeflateManager__MIN_LOOKAHEAD
        _MIN_MATCH = DeflateManager._DeflateManager__MIN_MATCH

        hash_head = 0
        bflush = False

        while True:
            if self.lookahead < _MIN_LOOKAHEAD:
                self.fill_window()
                if self.lookahead < _MIN_LOOKAHEAD and flush == FlushType.None_:
                    return BlockState.NeedMore
                if self.lookahead == 0:
                    break

            if self.lookahead >= _MIN_MATCH:
                self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[self.strstart + (_MIN_MATCH - 1)] & 0xff)) & self.hash_mask
                hash_head = self.head[self.ins_h] & 0xffff
                self.prev[self.strstart & self.w_mask] = self.head[self.ins_h]
                self.head[self.ins_h] = _to_short(self.strstart)

            self.prev_length = self.match_length
            self.prev_match = self.match_start
            self.match_length = _MIN_MATCH - 1

            if (hash_head != 0 and self.prev_length < self.config.MaxLazy
                    and ((self.strstart - hash_head) & 0xffff) <= self.w_size - _MIN_LOOKAHEAD):
                if self.compressionStrategy != CompressionStrategy.HuffmanOnly:
                    self.match_length = self.longest_match(hash_head)

                if self.match_length <= 5 and (self.compressionStrategy == CompressionStrategy.Filtered or
                                               (self.match_length == _MIN_MATCH and self.strstart - self.match_start > 4096)):
                    self.match_length = _MIN_MATCH - 1

            if self.prev_length >= _MIN_MATCH and self.match_length <= self.prev_length:
                max_insert = self.strstart + self.lookahead - _MIN_MATCH

                bflush = self.tr_tally(self.strstart - 1 - self.prev_match, self.prev_length - _MIN_MATCH)

                self.lookahead -= (self.prev_length - 1)
                self.prev_length -= 2
                while True:
                    self.strstart += 1
                    if self.strstart <= max_insert:
                        self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[self.strstart + (_MIN_MATCH - 1)] & 0xff)) & self.hash_mask
                        hash_head = self.head[self.ins_h] & 0xffff
                        self.prev[self.strstart & self.w_mask] = self.head[self.ins_h]
                        self.head[self.ins_h] = _to_short(self.strstart)
                    self.prev_length -= 1
                    if self.prev_length == 0:
                        break
                self.match_available = 0
                self.match_length = _MIN_MATCH - 1
                self.strstart += 1

                if bflush:
                    self.flush_block_only(False)
                    if self._codec.available_bytes_out == 0:
                        return BlockState.NeedMore

            elif self.match_available != 0:
                bflush = self.tr_tally(0, self.window[self.strstart - 1] & 0xff)

                if bflush:
                    self.flush_block_only(False)
                self.strstart += 1
                self.lookahead -= 1
                if self._codec.available_bytes_out == 0:
                    return BlockState.NeedMore

            else:
                self.match_available = 1
                self.strstart += 1
                self.lookahead -= 1

        if self.match_available != 0:
            bflush = self.tr_tally(0, self.window[self.strstart - 1] & 0xff)
            self.match_available = 0
        self.flush_block_only(flush == FlushType.Finish)

        if self._codec.available_bytes_out == 0:
            if flush == FlushType.Finish:
                return BlockState.FinishStarted
            return BlockState.NeedMore

        return BlockState.FinishDone if flush == FlushType.Finish else BlockState.BlockDone

    def end(self) -> int:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        if (self.status != DeflateManager._DeflateManager__INIT_STATE
                and self.status != DeflateManager._DeflateManager__BUSY_STATE
                and self.status != DeflateManager._DeflateManager__FINISH_STATE):
            return Z_STREAM_ERROR
        self.pending = None
        self.head = None
        self.prev = None
        self.window = None
        return Z_DATA_ERROR if self.status == DeflateManager._DeflateManager__BUSY_STATE else Z_OK

    def set_dictionary(self, dictionary: list[int]) -> int:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_LOOKAHEAD = DeflateManager._DeflateManager__MIN_LOOKAHEAD
        _MIN_MATCH = DeflateManager._DeflateManager__MIN_MATCH

        if dictionary is None or self.status != DeflateManager._DeflateManager__INIT_STATE:
            raise ZlibException("Stream error.")

        length = len(dictionary)
        index = 0

        self._codec._Adler32 = adler_32(self._codec._Adler32, dictionary, 0, len(dictionary))

        if length < _MIN_MATCH:
            return Z_OK
        if length > self.w_size - _MIN_LOOKAHEAD:
            length = self.w_size - _MIN_LOOKAHEAD
            index = len(dictionary) - length

        self.window[0:length] = dictionary[index:index + length]
        self.strstart = length
        self.block_start = length

        self.ins_h = self.window[0] & 0xff
        self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[1] & 0xff)) & self.hash_mask

        for n in range(0, length - _MIN_MATCH + 1):
            self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[n + (_MIN_MATCH - 1)] & 0xff)) & self.hash_mask
            self.prev[n & self.w_mask] = self.head[self.ins_h]
            self.head[self.ins_h] = _to_short(n)
        return Z_OK

    def set_params(self, level: CompressionLevel, strategy: CompressionStrategy) -> int:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        result = Z_OK

        if self.compressionLevel != level:
            new_config = DeflateManager.Config.lookup(level)

            if new_config.Flavor != self.config.Flavor and self._codec.total_bytes_in != 0:
                result = self._codec.deflate(FlushType.Partial)

            self.compressionLevel = level
            self.config = new_config
            self._DeflateManager__deflate_method = self.config.Flavor

        self.compressionStrategy = strategy
        return result

    def initialize_lazy_match(self) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_MATCH = DeflateManager._DeflateManager__MIN_MATCH

        self.window_size = 2 * self.w_size

        for i in range(self.hash_size):
            self.head[i] = 0

        self.config = DeflateManager.Config.lookup(self.compressionLevel)
        self._DeflateManager__deflate_method = self.config.Flavor
        self.strstart = 0
        self.block_start = 0
        self.lookahead = 0
        self.match_length = _MIN_MATCH - 1
        self.prev_length = _MIN_MATCH - 1
        self.match_available = 0
        self.ins_h = 0

    def fill_window(self) -> None:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_LOOKAHEAD = DeflateManager._DeflateManager__MIN_LOOKAHEAD
        _MIN_MATCH = DeflateManager._DeflateManager__MIN_MATCH

        while True:
            more = self.window_size - self.lookahead - self.strstart

            if more == 0 and self.strstart == 0 and self.lookahead == 0:
                more = self.w_size
            elif more == -1:
                more -= 1
            elif self.strstart >= self.w_size + self.w_size - _MIN_LOOKAHEAD:
                self.window[0:self.w_size] = self.window[self.w_size:self.w_size + self.w_size]
                self.match_start -= self.w_size
                self.strstart -= self.w_size
                self.block_start -= self.w_size

                n = self.hash_size
                p = n
                while True:
                    p -= 1
                    m = self.head[p] & 0xffff
                    self.head[p] = _to_short(m - self.w_size if m >= self.w_size else 0)
                    n -= 1
                    if n == 0:
                        break

                n = self.w_size
                p = n
                while True:
                    p -= 1
                    m = self.prev[p] & 0xffff
                    self.prev[p] = _to_short(m - self.w_size if m >= self.w_size else 0)
                    n -= 1
                    if n == 0:
                        break
                more += self.w_size

            if self._codec.available_bytes_in == 0:
                return

            n = self._codec.read_buffer(self.window, self.strstart + self.lookahead, more)
            self.lookahead += n

            if self.lookahead >= _MIN_MATCH:
                self.ins_h = self.window[self.strstart] & 0xff
                self.ins_h = (((self.ins_h) << self.hash_shift) ^ (self.window[self.strstart + 1] & 0xff)) & self.hash_mask

            if not (self.lookahead < _MIN_LOOKAHEAD and self._codec.available_bytes_in != 0):
                break

    def flush_block_only(self, eof: bool) -> None:
        start = self.block_start if self.block_start >= 0 else -1
        self.tr_flush_block(start, self.strstart - self.block_start, eof)
        self.block_start = self.strstart
        self._codec.flush_pending()

    def longest_match(self, cur_match: int) -> int:
        from aspose.foundation.zip.deflatemanager import DeflateManager
        _MIN_LOOKAHEAD = DeflateManager._DeflateManager__MIN_LOOKAHEAD
        _MAX_MATCH = DeflateManager._DeflateManager__MAX_MATCH

        chain_length = self.config.MaxChainLength
        scan = self.strstart
        best_len = self.prev_length
        limit = (self.strstart - (self.w_size - _MIN_LOOKAHEAD)
                 if self.strstart > (self.w_size - _MIN_LOOKAHEAD) else 0)

        nice_length = self.config.NiceLength

        wmask = self.w_mask

        strend = self.strstart + _MAX_MATCH
        scan_end1 = self.window[scan + best_len - 1]
        scan_end = self.window[scan + best_len]

        if self.prev_length >= self.config.GoodLength:
            chain_length >>= 2

        if nice_length > self.lookahead:
            nice_length = self.lookahead

        while True:
            match = cur_match

            if not (self.window[match + best_len] != scan_end
                    or self.window[match + best_len - 1] != scan_end1
                    or self.window[match] != self.window[scan]
                    or self.window[match + 1] != self.window[scan + 1]):
                scan += 2
                match += 2

                while True:
                    for _ in range(8):
                        scan += 1
                        match += 1
                        if self.window[scan] != self.window[match]:
                            break
                    else:
                        if scan < strend:
                            continue
                    break

                length = _MAX_MATCH - (strend - scan)
                scan = strend - _MAX_MATCH

                if length > best_len:
                    self.match_start = cur_match
                    best_len = length
                    if length >= nice_length:
                        break
                    scan_end1 = self.window[scan + best_len - 1]
                    scan_end = self.window[scan + best_len]

            cur_match = self.prev[cur_match & wmask] & 0xffff
            if not (cur_match > limit):
                break
            chain_length -= 1
            if chain_length == 0:
                break

        if best_len <= self.lookahead:
            return best_len
        return self.lookahead