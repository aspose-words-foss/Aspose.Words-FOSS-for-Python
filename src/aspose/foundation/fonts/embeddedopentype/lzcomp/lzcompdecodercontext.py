from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.embeddedopentype.lzcomp.adaptivehuffmancodec import AdaptiveHuffmanCodec
    from aspose.foundation.io.bitbinaryiobase import BitBinaryIoBase
else:
    AdaptiveHuffmanCodec = _lazy_import(globals(), 'AdaptiveHuffmanCodec', 'aspose.foundation.fonts.embeddedopentype.lzcomp.adaptivehuffmancodec', 'AdaptiveHuffmanCodec')


class LzCompDecoderContext:
    PreLoadDataSize: int = 2 * 32 * 96 + 4 * 256
    DistanceWidth: int = 3
    __lenght_width: int = 3
    __distance_min: int = 1

    def __init__(self, outputLength: int, bitIo: BitBinaryIoBase) -> None:
        self.__output_length: int = outputLength
        self.init_symbols_count()
        self.create_distance_coder(bitIo)
        self.create_length_coder(bitIo)
        self.create_symbol_coder(bitIo)
        self.init_pre_load_data()

    def create_distance_coder(self, bitIo: BitBinaryIoBase) -> None:
        self.__distance_coder: AdaptiveHuffmanCodec = AdaptiveHuffmanCodec(
            1 << LzCompDecoderContext.DistanceWidth, bitIo)
        for _ in range(2):
            for j in range(1 << LzCompDecoderContext.DistanceWidth):
                self.__distance_coder.increase_symbol_weight(j)

    def create_length_coder(self, bitIo: BitBinaryIoBase) -> None:
        self.__length_coder: AdaptiveHuffmanCodec = AdaptiveHuffmanCodec(
            1 << LzCompDecoderContext.__lenght_width, bitIo)
        for _ in range(2):
            for j in range(1 << LzCompDecoderContext.__lenght_width):
                self.__length_coder.increase_symbol_weight(j)

    def create_symbol_coder(self, bitIo: BitBinaryIoBase) -> None:
        self.__symbol_coder: AdaptiveHuffmanCodec = AdaptiveHuffmanCodec(
            self.__symbols_count, bitIo)
        self.__symbol_coder.increase_symbol_weight(256)
        self.__symbol_coder.increase_symbol_weight(257)
        for _ in range(12):
            self.__symbol_coder.increase_symbol_weight(self.__dup_2_command_symbol)
        for _ in range(6):
            self.__symbol_coder.increase_symbol_weight(self.__dup_4_command_symbol)

    @property
    def distance_coder(self) -> AdaptiveHuffmanCodec:
        return self.__distance_coder

    @property
    def distance_max(self) -> int:
        return self.__distance_max

    @property
    def dup_2_command_symbol(self) -> int:
        return self.__dup_2_command_symbol

    @property
    def dup_4_command_symbol(self) -> int:
        return self.__dup_4_command_symbol

    @property
    def dup_6_command_symbol(self) -> int:
        return self.__dup_6_command_symbol

    def init_pre_load_data(self) -> None:
        self.__pre_load_data: list[int] = [0] * LzCompDecoderContext.PreLoadDataSize
        position = 0
        for i in range(32):
            for j in range(96):
                self.__pre_load_data[position] = i
                position += 1
                self.__pre_load_data[position] = j
                position += 1
        for i in range(256):
            for _ in range(4):
                self.__pre_load_data[position] = i & 0xFF
                position += 1

    def init_symbols_count(self) -> None:
        number_distance_ranges = 1
        self.__distance_max: int = (
            LzCompDecoderContext.__distance_min
            + (1 << (LzCompDecoderContext.DistanceWidth * number_distance_ranges))
            - 1)
        while self.distance_max < self.__output_length:
            number_distance_ranges += 1
            self.__distance_max = (
                LzCompDecoderContext.__distance_min
                + (1 << (LzCompDecoderContext.DistanceWidth * number_distance_ranges))
                - 1)
        self.__dup_2_command_symbol: int = (
            256 + (1 << LzCompDecoderContext.__lenght_width) * number_distance_ranges)
        self.__dup_4_command_symbol: int = self.__dup_2_command_symbol + 1
        self.__dup_6_command_symbol: int = self.__dup_4_command_symbol + 1
        self.__symbols_count: int = self.__dup_6_command_symbol + 1

    @property
    def length_coder(self) -> AdaptiveHuffmanCodec:
        return self.__length_coder

    @property
    def max_index(self) -> int:
        return self.__output_length + LzCompDecoderContext.PreLoadDataSize

    @property
    def pre_load_data(self) -> list[int]:
        return self.__pre_load_data

    @property
    def symbol_coder(self) -> AdaptiveHuffmanCodec:
        return self.__symbol_coder