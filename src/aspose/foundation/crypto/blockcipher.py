from __future__ import annotations
import typing
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentException
    from org_bouncycastle import CipherStream
    from org_bouncycastle import IBlockCipher
    from org_bouncycastle import IBufferedCipher
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    CipherStream = _lazy_import(globals(), 'CipherStream', 'org_bouncycastle', 'CipherStream')
    IBufferedCipher = _lazy_import(globals(), 'IBufferedCipher', 'org_bouncycastle', 'IBufferedCipher')


class BlockCipher:
    @overload
    def __init__(self, cipher: IBufferedCipher, /) -> None: ...
    @overload
    def __init__(self, cipher: IBlockCipher, /) -> None: ...
    def __init__(self, cipher: IBufferedCipher | IBlockCipher, /) -> None:
        self.ensure_exists(cipher)
        self.__buffered_cipher: IBufferedCipher = None
        self.__block_cipher: IBlockCipher = None
        if isinstance(cipher, IBufferedCipher):
            self.__buffered_cipher = cipher
        else:
            self.__block_cipher = cipher

    @overload
    def do_final(self) -> list[int]: ...
    @overload
    def do_final(self, outBytes: list[int], pos: int, /) -> int: ...
    def do_final(self, outBytes: list[int] = ..., pos: int = ..., /) -> list[int] | int:
        self.ensure_exists(self.__buffered_cipher)
        if outBytes is ...:
            return self.__buffered_cipher.do_final()
        return self.__buffered_cipher.do_final(outBytes, pos)

    def do_transform(self, srcStream: typing.IO[bytes], dstStream: typing.IO[bytes]) -> None:
        self.ensure_exists(self.__buffered_cipher)
        outCipherStream = CipherStream(srcStream, self.__buffered_cipher, None)
        streamutil.copy_stream(outCipherStream, dstStream)

    @staticmethod
    def ensure_exists(cipher: object) -> None:
        if cipher is None:
            raise ArgumentException("Cipher cannot be null")

    def get_block_size(self) -> int:
        if self.__buffered_cipher is not None:
            return self.__buffered_cipher.get_block_size()
        return self.__block_cipher.get_block_size()

    def get_output_size(self, inLen: int) -> int:
        self.ensure_exists(self.__buffered_cipher)
        return self.__buffered_cipher.get_output_size(inLen)

    def process_block(self, inBytes: list[int], inOff: int, outBytes: list[int], outOff: int) -> None:
        self.ensure_exists(self.__block_cipher)
        self.__block_cipher.process_block(inBytes, inOff, outBytes, outOff)

    @overload
    def process_bytes(self, input: list[int], inOff: int, length: int, /) -> list[int]: ...
    @overload
    def process_bytes(self, inputBytes: list[int], outputBytes: list[int], v: int, /) -> int: ...
    @overload
    def process_bytes(self, input: list[int], inOff: int, length: int, output: list[int], outOff: int, /) -> int: ...
    def process_bytes(self, input: list[int], inOff: int | list[int], length: int, output: list[int] = ..., outOff: int = ..., /) -> list[int] | int:
        self.ensure_exists(self.__buffered_cipher)
        if output is ...:
            # (input, inOff, length), or (inputBytes, outputBytes, v)
            return self.__buffered_cipher.process_bytes(input, inOff, length)
        return self.__buffered_cipher.process_bytes(input, inOff, length, output, outOff)

    def process_bytes_via_cipher_stream(self, input: list[int], inOff: int, inLen: int, outBytes: list[int], v: int) -> int:
        self.ensure_exists(self.__buffered_cipher)
        with MemoryStream(input, 0, len(input)) as memoryStream:
            with CipherStream(memoryStream, self.__buffered_cipher, None) as cryptoStream:
                streamutil.read(cryptoStream, outBytes, 0, len(outBytes))
        return len(outBytes)

    def process_data(self, inBytes: list[int], outBytes: list[int]) -> None:
        self.ensure_exists(self.__block_cipher)
        if len(inBytes) % self.__block_cipher.get_block_size() != 0:
            raise ArgumentException("Data size is not rounded to the cipher block size.")
        if len(outBytes) < len(inBytes):
            raise ArgumentException("Not enough bytes in output array")
        blockSize = self.__block_cipher.get_block_size()
        for i in range(0, len(inBytes), blockSize):
            self.process_block(inBytes, i, outBytes, i)

    def reset(self) -> None:
        if self.__buffered_cipher is not None:
            self.__buffered_cipher.reset()
        if self.__block_cipher is not None:
            self.__block_cipher.reset()