from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.ole.rlecompressor.rletoken import RleToken
    from aspose.words_foss.rw.ole.rlecompressor.tokensequence import TokenSequence
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    RleToken = _lazy_import(globals(), 'RleToken', 'aspose.words_foss.rw.ole.rlecompressor.rletoken', 'RleToken')
    TokenSequence = _lazy_import(globals(), 'TokenSequence', 'aspose.words_foss.rw.ole.rlecompressor.tokensequence', 'TokenSequence')


def _int32(value: int) -> int:
    return ((value + 2**31) & 0xFFFFFFFF) - 2**31


class RleCompressor:
    __signature_byte: int = 1
    __max_bytes_per_chunk: int = 4096
    __max_tokens_per_sequence: int = 8
    __padding_byte: int = 0

    def __init__(self, chunk: list[int], writer: BinaryWriter) -> None:
        self.__uncompressed_chunk: list[int] = chunk
        self.__token_sequences: list[TokenSequence] = []
        self.__sequence: TokenSequence = TokenSequence()
        self.__writer: BinaryWriter = writer
        self.__compressed_size: int = 0

    def add_token(self, token: RleToken) -> None:
        if self.__sequence.tokens_count == RleCompressor.__max_tokens_per_sequence:
            self.__token_sequences.append(self.__sequence)
            self.__sequence = TokenSequence()
            self.__compressed_size += 1

        self.__sequence.add_token(token)

    @staticmethod
    def compress(inStream: typing.IO[bytes], outStream: MemoryStream) -> None:
        writer = BinaryWriter(outStream)

        writer.write_byte(RleCompressor.__signature_byte)

        with BinaryReader(inStream) as reader:
            while reader.base_stream.tell() < streams.length(reader.base_stream):
                bytes_to_read = _int32(
                    streams.length(reader.base_stream) - reader.base_stream.tell()
                )
                if bytes_to_read > RleCompressor.__max_bytes_per_chunk:
                    bytes_to_read = RleCompressor.__max_bytes_per_chunk

                decompressed_chunk = reader.read_bytes(bytes_to_read)

                compressor = RleCompressor(decompressed_chunk, writer)
                compressor.write_compressed_chunk()

    @staticmethod
    def decompress(inStream: typing.IO[bytes], outStream: MemoryStream) -> None:
        reader = BinaryReader(inStream)
        writer = BinaryWriter(outStream)

        signature_byte = reader.read_byte()

        while reader.base_stream.tell() < streams.length(reader.base_stream) - 1:
            # Chunks array.
            decompressed_chunk_start = _int32(writer.base_stream.tell())

            chunk_start = _int32(reader.base_stream.tell())

            compressed_header = reader.read_u_int_16()
            compressed_chunk_size = (compressed_header & 0xFFF) + 3
            compressed_chunk_signature = (compressed_header >> 12) & 0x7
            compressed_chunk_flag = (compressed_header >> 15) != 0

            if compressed_chunk_flag:
                while reader.base_stream.tell() < chunk_start + compressed_chunk_size:
                    # Tokens array.
                    flag_byte = reader.read_byte()
                    i = 0
                    while i < 8 and reader.base_stream.tell() < chunk_start + compressed_chunk_size:
                        literal = (flag_byte & 1) == 0
                        if literal:
                            literal_token = reader.read_byte()
                            writer.write_byte(literal_token)
                        else:
                            copy_token = reader.read_u_int_16()
                            difference = _int32(writer.base_stream.tell()) - decompressed_chunk_start

                            RleToken.write_decompressed_token(copy_token, difference, writer)

                        flag_byte >>= 1
                        i += 1
            else:
                # So far seen only compressed chunks.
                raise InvalidOperationException()

    def get_token(self, position: int) -> RleToken:
        # [MS-OVBA] 2.4.1.3.19.4 Matching
        decompressed_current = position
        decompressed_end = len(self.__uncompressed_chunk)
        decompressed_chunk_start = 0

        candidate = decompressed_current - 1

        best_length = 0
        best_candidate = 0

        while candidate >= decompressed_chunk_start:
            c = candidate
            d = decompressed_current
            match_length = 0

            while d < decompressed_end and self.__uncompressed_chunk[d] == self.__uncompressed_chunk[c]:
                match_length += 1
                c += 1
                d += 1

            if match_length > best_length:
                best_length = match_length
                best_candidate = candidate
            candidate -= 1

        if best_length >= 3:
            return RleToken.copy_token(position, best_candidate, best_length)
        else:
            return RleToken.literal_token(self.__uncompressed_chunk[position])

    def read_data(self) -> None:
        self.__token_sequences.clear()

        self.__compressed_size = 0

        position = 0

        while position < len(self.__uncompressed_chunk) and self.__compressed_size < RleCompressor.__max_bytes_per_chunk:
            token = self.get_token(position)
            position += token.length
            self.add_token(token)
            self.__compressed_size += len(token.bytes)

        if self.__sequence.tokens_count > 0:
            self.__token_sequences.append(self.__sequence)
            self.__compressed_size += 1

    def write_compressed(self) -> None:
        header = (0xB000 | (self.__compressed_size - 1)) & 0xFFFF

        self.__writer.write_u_int_16(header)

        for seq in self.__token_sequences:
            self.__writer.write_bytes(seq.get_data())

    def write_compressed_chunk(self) -> None:
        self.read_data()

        if self.__compressed_size >= RleCompressor.__max_bytes_per_chunk:
            self.write_raw_chunk()
        else:
            self.write_compressed()

    def write_raw_chunk(self) -> None:
        header = (0x3000 | (RleCompressor.__max_bytes_per_chunk - 1)) & 0xFFFF

        self.__writer.write_u_int_16(header)
        self.__writer.write_bytes(self.__uncompressed_chunk)

        pad_length = RleCompressor.__max_bytes_per_chunk - len(self.__uncompressed_chunk)
        for _ in range(pad_length):
            self.__writer.write_byte(RleCompressor.__padding_byte)