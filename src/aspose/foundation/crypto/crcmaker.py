from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto.crcencoding import CrcEncoding
else:
    CrcEncoding = _lazy_import(globals(), 'CrcEncoding', 'aspose.foundation.crypto.crcencoding', 'CrcEncoding')


class CrcMaker:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, encoding: CrcEncoding, /) -> None: ...
    def __init__(self, encoding: CrcEncoding = ..., /) -> None:
        self.__order: int = 16
        self.__polynom: int = 0x1021
        self.__direct: int = 1
        self.__crcinit: int = 0xFFFF
        self.__crcxor: int = 0x0
        self.__revin: int = 0
        self.__revout: int = 0
        self.__crcmask: int = 0
        self.__crchighbit: int = 0
        self.__crcinit_direct: int = 0
        self.__crctab: list[int] = [0] * 256
        self.__encoding: CrcEncoding
        if encoding is ...:
            self.set_encoding(CrcEncoding.CRC32)
        else:
            self.set_encoding(encoding)

    @property
    def encoding(self) -> CrcEncoding:
        return self.__encoding

    def make_crc(self, p: list[int]) -> int:
        # fast lookup table algorithm without augmented zero bytes, e.g. used in pkzip.
        # only usable with polynom orders of 8, 16, 24 or 32.
        crc = self.__crcinit_direct
        if self.__revin != 0:
            crc = self.reflect(crc, self.__order)
        if self.__revin == 0:
            # C# lets the long wrap here; only the low `order` bits ever reach the
            # result, so keeping crc within crcmask gives the same value
            for i in range(len(p)):
                crc = ((crc << 8) ^ self.__crctab[((crc >> (self.__order - 8)) & 0xFF) ^ p[i]]) & self.__crcmask
        else:
            for i in range(len(p)):
                crc = (crc >> 8) ^ self.__crctab[(crc & 0xFF) ^ p[i]]
        if (self.__revout ^ self.__revin) != 0:
            crc = self.reflect(crc, self.__order)
        crc ^= self.__crcxor
        crc &= self.__crcmask
        # (int)crc: keeps the low 32 bits, read as a signed int
        return ((crc + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    def set_encoding(self, encoding: CrcEncoding) -> None:
        self.__encoding = encoding
        if encoding == CrcEncoding.CRC16:
            self.__order = 16
            self.__direct = 1
            self.__polynom = 0x8005
            self.__crcinit = 0x0
            self.__crcxor = 0x0
            self.__revin = 1
            self.__revout = 1
        elif encoding == CrcEncoding.CRC_CCITT_Reverse:
            self.__order = 16
            self.__direct = 1
            self.__polynom = 0x1021
            self.__crcinit = 0x0
            self.__crcxor = 0x0
            self.__revin = 1
            self.__revout = 1
        elif encoding == CrcEncoding.CRC_CCITT:
            self.__order = 16
            self.__direct = 1
            self.__polynom = 0x1021
            self.__crcinit = 0xFFFF
            self.__crcxor = 0x0
            self.__revin = 0
            self.__revout = 0
        else:
            # CRC32, and every other value (the C# default label)
            self.__order = 32
            self.__direct = 1
            self.__polynom = 0x4C11DB7
            self.__crcinit = 0xFFFFFFFF
            self.__crcxor = 0xFFFFFFFF
            self.__revin = 1
            self.__revout = 1

        # constant bit masks for the whole CRC and its high bit
        self.__crcmask = ((((1 << (self.__order - 1)) - 1) << 1) | 1)
        self.__crchighbit = 1 << (self.__order - 1)

        # generate lookup table
        self.generate_crc_table()

        if self.__direct == 0:
            crc = self.__crcinit
            for _ in range(self.__order):
                bit = crc & self.__crchighbit
                crc <<= 1
                if bit != 0:
                    crc ^= self.__polynom
            crc &= self.__crcmask
            self.__crcinit_direct = crc
        else:
            self.__crcinit_direct = self.__crcinit
            crc = self.__crcinit
            for _ in range(self.__order):
                bit = crc & 1
                if bit != 0:
                    crc ^= self.__polynom
                crc >>= 1

    def generate_crc_table(self) -> None:
        # make CRC lookup table used by table algorithms
        for i in range(256):
            crc = i
            if self.__revin != 0:
                crc = self.reflect(crc, 8)
            crc <<= self.__order - 8
            for _ in range(8):
                bit = crc & self.__crchighbit
                crc <<= 1
                if bit != 0:
                    crc ^= self.__polynom
            if self.__revin != 0:
                crc = self.reflect(crc, self.__order)
            crc &= self.__crcmask
            self.__crctab[i] = crc

    @staticmethod
    def reflect(crc: int, bitnum: int) -> int:
        # reflects the lower 'bitnum' bits of 'crc'
        j = 1
        crcout = 0
        i = 1 << (bitnum - 1)
        while i != 0:
            if (crc & i) != 0:
                crcout |= j
            j <<= 1
            i >>= 1
        return crcout