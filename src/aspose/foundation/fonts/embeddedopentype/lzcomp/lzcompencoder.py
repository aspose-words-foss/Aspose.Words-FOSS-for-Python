from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import bitutil
    from aspose.foundation.io.bitbinarywriter import BitBinaryWriter
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompdecodercontext import LzCompDecoderContext
    from aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompencodercontext import LzCompEncoderContext
    from aspose.foundation.fonts.embeddedopentype.lzcomp.rlecoder import RleCoder
else:
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    BitBinaryWriter = _lazy_import(globals(), 'BitBinaryWriter', 'aspose.foundation.io.bitbinarywriter', 'BitBinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    LzCompDecoderContext = _lazy_import(globals(), 'LzCompDecoderContext', 'aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompdecodercontext', 'LzCompDecoderContext')
    LzCompEncoderContext = _lazy_import(globals(), 'LzCompEncoderContext', 'aspose.foundation.fonts.embeddedopentype.lzcomp.lzcompencodercontext', 'LzCompEncoderContext')
    RleCoder = _lazy_import(globals(), 'RleCoder', 'aspose.foundation.fonts.embeddedopentype.lzcomp.rlecoder', 'RleCoder')


def _idiv(a: int, b: int) -> int:
    """C# integer division: truncates toward zero."""
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


class LzCompEncoder:
    __max_two_bytes_distance: int = 512
    __min_length: int = 2
    __min_length_3: int = 3
    __width_of_length: int = 3
    __bit_range: int = __width_of_length - 1
    __min_distance: int = 1
    __width_of_distance: int = 3
    __bit_mask: int = (1 << __width_of_distance) - 1
    __max_symbol_nodes_in_cache: int = 16

    class Match:
        def __init__(self) -> None:
            self.__length: int = 0
            self.__distance: int = 0
            self.__gain: int = 0
            self.__copy_cost: int = 0

        @property
        def copy_cost(self) -> int:
            return self.__copy_cost

        @copy_cost.setter
        def copy_cost(self, value: int) -> None:
            self.__copy_cost = value

        @property
        def cost_per_byte(self) -> int:
            return _idiv(self.copy_cost, self.length) if self.length != 0 else 0

        @property
        def distance(self) -> int:
            return self.__distance

        @distance.setter
        def distance(self, value: int) -> None:
            self.__distance = value

        @property
        def gain(self) -> int:
            return self.__gain

        @gain.setter
        def gain(self, value: int) -> None:
            self.__gain = value

        @property
        def length(self) -> int:
            return self.__length

        @length.setter
        def length(self, value: int) -> None:
            self.__length = value

    @staticmethod
    def encode(data: list[int], isRleEncoded: bool) -> list[int]:
        stream = MemoryStream()  # Will be disposed with writer.
        with BitBinaryWriter(stream, True) as writer:
            writer.write_bit(isRleEncoded)
            writer.write_value(len(data), 24)

            context = LzCompEncoderContext(data, writer)

            index = len(context.pre_load_data)
            while index < context.max_index:
                cur_pos = index
                match = LzCompEncoder.make_copy_decision(context, index)
                index += 1
                if match.length > 0:
                    # The piece of data which already met is found. Write length and distance for it.
                    distance_ranges = LzCompEncoder.get_number_of_distance_ranges(match.distance)
                    LzCompEncoder.encode_length(context, match.length, match.distance, distance_ranges)
                    LzCompEncoder.encode_distance(context, match.distance, distance_ranges)

                    for _j in range(1, match.length):
                        context.update_hash_table(index)
                        index += 1
                else:
                    symbol = context.get_symbol(cur_pos)
                    if cur_pos >= 2 and symbol == context.get_symbol(cur_pos - 2):
                        # The symbol met two positions earlier. Write one byte command.
                        context.symbol_coder.write_symbol_and_update_tree(context.dup_2_command_symbol)
                    elif cur_pos >= 4 and symbol == context.get_symbol(cur_pos - 4):
                        # The symbol met four positions earlier. Write one byte command.
                        context.symbol_coder.write_symbol_and_update_tree(context.dup_4_command_symbol)
                    elif cur_pos >= 6 and symbol == context.get_symbol(cur_pos - 6):
                        # The symbol met six positions earlier. Write one byte command.
                        context.symbol_coder.write_symbol_and_update_tree(context.dup_6_command_symbol)
                    else:
                        # The symbol did not meet yet. Just write it.
                        context.symbol_coder.write_symbol_and_update_tree(symbol)

            writer.flush()
            return stream.to_array()

    @staticmethod
    def encode_distance(context: LzCompEncoderContext, distance: int, distanceRanges: int) -> None:
        value = distance - LzCompEncoder.__min_distance
        distance_ranges_count = (distanceRanges - 1) * LzCompEncoder.__width_of_distance

        i = distance_ranges_count
        while i >= 0:
            distance_symbol = (value >> i) & LzCompEncoder.__bit_mask
            context.distance_coder.write_symbol_and_update_tree(distance_symbol)
            i -= LzCompEncoder.__width_of_distance

    @staticmethod
    def encode_length(context: LzCompEncoderContext, length: int, distance: int, numDistRanges: int) -> None:
        value = length - (LzCompEncoder.__min_length_3
                          if distance >= LzCompEncoder.__max_two_bytes_distance
                          else LzCompEncoder.__min_length)

        bits_used = bitutil.bits_used(value)

        i = LzCompEncoder.__bit_range
        while i < bits_used:
            i += LzCompEncoder.__bit_range
        mask = 1 << (i - 1)

        symbol = 2 if bits_used > LzCompEncoder.__bit_range else 0

        # Repeat gBitRange times, hard-wire so that we do not have to loop
        if (value & mask) != 0:
            symbol |= 1
        mask >>= 1
        symbol <<= 1
        if (value & mask) != 0:
            symbol |= 1
        mask >>= 1

        context.symbol_coder.write_symbol_and_update_tree(
            256 + symbol + (numDistRanges - 1) * (1 << LzCompEncoder.__width_of_length))

        i = bits_used - LzCompEncoder.__bit_range
        while i >= 1:
            symbol = 2 if i > LzCompEncoder.__bit_range else 0

            # Repeat gBitRange times, hard-wire so that we do not have to loop
            if (value & mask) != 0:
                symbol |= 1
            mask >>= 1
            symbol <<= 1
            if (value & mask) != 0:
                symbol |= 1
            mask >>= 1

            i -= LzCompEncoder.__bit_range

            context.length_coder.write_symbol_and_update_tree(symbol)

    @staticmethod
    def find_match(context: LzCompEncoderContext, indexInData: int) -> LzCompEncoder.Match:
        len_max_cost_cache = 32
        literal_cost_cache = [0] * (len_max_cost_cache + 1)

        best_match = LzCompEncoder.Match()

        hash_nodes_count = 0
        max_index_minus_index = context.max_index - indexInData
        max_computed_length = 0

        if max_index_minus_index > 1:
            # Store in hash 2-bytes values.
            symbol = context.get_two_bytes_symbol(indexInData)

            prev_hash_node = None
            cur_hash_node = context.hash_table[symbol]
            while cur_hash_node is not None:
                index_browsed = cur_hash_node.index
                distance = indexInData - index_browsed

                hash_nodes_count += 1
                if (hash_nodes_count > LzCompEncoder.__max_symbol_nodes_in_cache
                        or distance > LzCompEncoderContext.MaxCopyDistance):
                    context.clear_hash(symbol, prev_hash_node, cur_hash_node)
                    break

                prev_hash_node = cur_hash_node
                cur_hash_node = cur_hash_node.next

                max_length = min(max_index_minus_index, indexInData - index_browsed)
                if max_length < LzCompEncoder.__min_length:
                    continue

                # Calculate length of the found coinciding piece.
                # Since we found first symbol (2 bytes) in hash, we can skip it.
                length = context.calc_length(index_browsed + 2, indexInData + 2, max_length - 2) + 2

                distance = distance - length + 1
                if distance > context.distance_max:
                    continue

                if length == 2 and distance >= LzCompEncoder.__max_two_bytes_distance:
                    continue

                if length <= best_match.length and distance > best_match.distance:
                    # Speed optimization.
                    if length <= best_match.length - 2:
                        continue

                    if distance > (best_match.distance << LzCompDecoderContext.DistanceWidth):
                        # Speed optimization.
                        if length < best_match.length:
                            continue
                        # Speed optimization.
                        if distance > (best_match.distance << (LzCompDecoderContext.DistanceWidth + 1)):
                            continue

                if length > max_computed_length:
                    computed_length = len_max_cost_cache if length > len_max_cost_cache else length

                    for i in range(max_computed_length, computed_length):
                        literal_cost = context.symbol_coder.get_symbol_cost(
                            context.get_symbol(indexInData + i))
                        literal_cost_cache[i + 1] = literal_cost_cache[i] + literal_cost

                    max_computed_length = computed_length
                    if length > len_max_cost_cache:
                        literal_cost = literal_cost_cache[len_max_cost_cache]
                        # Just approximate.
                        literal_cost += _idiv(literal_cost, len_max_cost_cache) * (length - len_max_cost_cache)
                    else:
                        literal_cost = literal_cost_cache[length]
                else:
                    literal_cost = literal_cost_cache[length]

                if literal_cost > best_match.gain:
                    dist_ranges = LzCompEncoder.get_number_of_distance_ranges(distance)
                    copy_cost = LzCompEncoder.get_encoded_length_cost(context, length, distance, dist_ranges)

                    # Conservatively assumes only one bit per range for distanceBitCount.
                    if literal_cost - copy_cost - (dist_ranges << 16) > best_match.gain:
                        copy_cost += LzCompEncoder.get_encoded_distance_cost(context, distance, dist_ranges)
                        gain = literal_cost - copy_cost

                        if gain > best_match.gain:
                            best_match.gain = gain
                            best_match.length = length
                            best_match.distance = distance
                            best_match.copy_cost = copy_cost

        return best_match

    @staticmethod
    def get_encoded_distance_cost(context: LzCompEncoderContext, distance: int, distanceRanges: int) -> int:
        value = distance - LzCompEncoder.__min_distance
        distance_ranges_count = (distanceRanges - 1) * LzCompEncoder.__width_of_distance

        distance_cost = 0
        i = distance_ranges_count
        while i >= 0:
            distance_symbol = (value >> i) & LzCompEncoder.__bit_mask
            distance_cost += context.distance_coder.get_symbol_cost(distance_symbol)
            i -= LzCompEncoder.__width_of_distance

        return distance_cost

    @staticmethod
    def get_encoded_length_cost(context: LzCompEncoderContext, length: int, distance: int, numDistRanges: int) -> int:
        value = length - (LzCompEncoder.__min_length_3
                          if distance >= LzCompEncoder.__max_two_bytes_distance
                          else LzCompEncoder.__min_length)

        bits_used = bitutil.bits_used(value)
        i = LzCompEncoder.__bit_range
        while i < bits_used:
            i += LzCompEncoder.__bit_range

        mask = 1 << (i - 1)
        symbol = 2 if bits_used > LzCompEncoder.__bit_range else 0

        # Repeat gBitRange times, hard-wire so that we do not have to loop.
        if (value & mask) != 0:
            symbol |= 1
        mask = mask >> 1
        symbol = symbol << 1
        if (value & mask) != 0:
            symbol |= 1
        mask = mask >> 1

        length_cost = context.symbol_coder.get_symbol_cost(
            256 + symbol + (numDistRanges - 1) * (1 << LzCompEncoder.__width_of_length))

        i = bits_used - LzCompEncoder.__bit_range
        while i >= 1:
            symbol = 2 if i > LzCompEncoder.__bit_range else 0

            # Repeat gBitRange times, hard-wire so that we do not have to loop.
            if (value & mask) != 0:
                symbol |= 1
            mask >>= 1
            symbol = symbol << 1
            if (value & mask) != 0:
                symbol = symbol | 1
            mask >>= 1

            i -= LzCompEncoder.__bit_range

            length_cost += context.length_coder.get_symbol_cost(symbol)

        return length_cost

    @staticmethod
    def get_number_of_distance_ranges(distance: int) -> int:
        bits_needed = bitutil.bits_used(distance - LzCompEncoder.__min_distance)
        distance_ranges = (bits_needed + LzCompEncoder.__width_of_distance - 1) // LzCompEncoder.__width_of_distance
        return distance_ranges

    @staticmethod
    def make_copy_decision(context: LzCompEncoderContext, index: int) -> LzCompEncoder.Match:
        match1 = LzCompEncoder.find_match(context, index)

        cur_pos = index
        context.update_hash_table(index)
        index += 1

        if match1.gain > 0:
            match2 = LzCompEncoder.find_match(context, index)
            symbol = context.get_symbol(cur_pos)
            symbol_cost = context.symbol_coder.get_symbol_cost(symbol)

            if (match2.gain >= match1.gain and
                    match1.cost_per_byte > _idiv(match2.cost_per_byte * match2.length + symbol_cost,
                                                 match2.length + 1)):
                match1.length = 0
            elif match1.length > 3:
                # Explore cutting back on match1.Length by one unit.
                match2 = LzCompEncoder.find_match(context, cur_pos + match1.length)
                if match2.length >= 2:
                    match3 = LzCompEncoder.find_match(context, cur_pos + match1.length - 1)
                    if match3.length > match2.length and match3.cost_per_byte < match2.cost_per_byte:
                        dist_ranges = LzCompEncoder.get_number_of_distance_ranges(match1.distance + 1)

                        len_bit_count = LzCompEncoder.get_encoded_length_cost(
                            context, match1.length - 1, match1.distance + 1, dist_ranges)
                        dist_bit_count = LzCompEncoder.get_encoded_distance_cost(
                            context, match1.distance + 1, dist_ranges)

                        cost1b = len_bit_count + dist_bit_count
                        cost1b += match3.cost_per_byte * match3.length

                        cost1a = match1.cost_per_byte * match1.length
                        cost1a += match2.cost_per_byte * match2.length

                        if (_idiv(cost1a, match1.length + match2.length)
                                > _idiv(cost1b, match1.length - 1 + match3.length)):
                            match1.length -= 1
                            match1.distance += 1

            if match1.length == 2:
                if cur_pos >= 2 and context.get_symbol(cur_pos) == context.get_symbol(cur_pos - 2):
                    dup2_cost = context.symbol_coder.get_symbol_cost(context.dup_2_command_symbol)
                    if (match1.cost_per_byte * 2) > (
                            dup2_cost + context.symbol_coder.get_symbol_cost(context.get_symbol(cur_pos + 1))):
                        match1.length = 0
                elif (cur_pos >= 1 and (cur_pos + 1) < context.max_index
                      and context.get_symbol(cur_pos + 1) == context.get_symbol(cur_pos - 1)):
                    dup2_cost = context.symbol_coder.get_symbol_cost(context.dup_2_command_symbol)
                    if (match1.cost_per_byte * 2) > (symbol_cost + dup2_cost):
                        match1.length = 0
        return match1

    @staticmethod
    def pack_data(data: list[int]) -> list[int]:
        # MS Word packs empty data arrays into four zero bytes.
        if data is None or len(data) == 0:
            return [0, 0, 0, 0]

        # LZComp encodes data only with size less than three bytes length.
        if (len(data) & 0xFF000000) != 0:
            raise ArgumentOutOfRangeException("data")

        rle_encoded = RleCoder.encode(data)
        # Only use run-length encoding if there is a clear benefit.
        is_rle_encoded = len(rle_encoded) < (len(data) * 3 // 4)
        data_source = rle_encoded if is_rle_encoded else data

        return LzCompEncoder.encode(data_source, is_rle_encoded)