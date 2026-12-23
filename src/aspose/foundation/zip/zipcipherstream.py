from __future__ import annotations
import typing

from dotnet.encoding import Stream
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.zip import cryptomode
    from aspose.foundation.zip.cryptomode import CryptoMode
    from dotnet.encoding import streams
    from dotnet.exceptions import IndexOutOfRangeException
    from dotnet.exceptions import NotImplementedException
    from aspose.foundation.zip.zipcrypto import ZipCrypto
else:
    cryptomode = _lazy_import(globals(), 'cryptomode', 'aspose.foundation.zip', 'cryptomode')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class ZipCipherStream(Stream):
    def __init__(self, s: typing.IO[bytes], cipher: ZipCrypto, mode: CryptoMode) -> None:
        super().__init__()
        self.__cipher: ZipCrypto = cipher
        self.__s: typing.IO[bytes] = s
        self.__mode: CryptoMode = mode

    @property
    def can_read(self) -> bool:
        return self.__mode == cryptomode.CryptoMode.Decrypt

    @property
    def can_seek(self) -> bool:
        return False

    @property
    def can_write(self) -> bool:
        return self.__mode == cryptomode.CryptoMode.Encrypt

    def flush(self) -> None:
        # Do nothing.
        pass

    @property
    def length(self) -> int:
        raise NotImplementedException()

    @property
    def position(self) -> int:
        raise NotImplementedException()

    @position.setter
    def position(self, value: int) -> None:
        raise NotImplementedException()

    def read(self, buffer: list[int], offset: int, count: int) -> int:
        if self.__mode == cryptomode.CryptoMode.Encrypt:
            raise NotImplementedException()

        db = [0] * count
        n = streams.read(self.__s, db, 0, count)
        decrypted = self.__cipher.decrypt_message(db, n)
        for i in range(n):
            index = offset + i
            if not 0 <= index < len(buffer):
                raise IndexOutOfRangeException()
            if not 0 <= i < len(decrypted):
                raise IndexOutOfRangeException()
            buffer[index] = decrypted[i]
        return n

    def seek(self, offset: int, origin: int) -> int:
        raise NotImplementedException()

    def set_length(self, value: int) -> None:
        raise NotImplementedException()

    def write(self, buffer: list[int], offset: int, count: int) -> None:
        if self.__mode == cryptomode.CryptoMode.Decrypt:
            raise NotImplementedException()

        # workitem 7696
        if count == 0:
            return

        if offset != 0:
            plaintext = [0] * count
            for i in range(count):
                index = offset + i
                if not 0 <= index < len(buffer):
                    raise IndexOutOfRangeException()
                plaintext[i] = buffer[index]
        else:
            plaintext = buffer

        encrypted = self.__cipher.encrypt_message(plaintext, count)
        streams.write(self.__s, encrypted, 0, len(encrypted))