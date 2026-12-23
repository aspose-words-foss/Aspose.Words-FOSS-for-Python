from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.exceptions import InvalidOperationException
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class EncryptionVerifier:
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, isAes: bool, /) -> None: ...
    def __init__(self, reader: BinaryReader = ..., isAes: bool = ..., /) -> None:
        self.SaltSize: int = 0
        self.Salt: list[int] = None
        self.EncryptedVerifier: list[int] = None
        self.VerifierHashSize: int = 0
        self.EncryptedVerifierHash: list[int] = None
        if reader is ...:
            return
        self.SaltSize = reader.read_int_32()
        if self.SaltSize != 16:
            raise InvalidOperationException("Unexpected salt size.")
        self.Salt = reader.read_bytes(self.SaltSize)
        self.EncryptedVerifier = reader.read_bytes(16)
        self.VerifierHashSize = reader.read_int_32()
        self.EncryptedVerifierHash = reader.read_bytes(32 if isAes else 20)

    def write(self, writer: BinaryWriter) -> None:
        writer.write_int_32(0x00000010)
        writer.write_bytes(self.Salt)
        writer.write_bytes(self.EncryptedVerifier)
        writer.write_int_32(0x00000014)
        writer.write_bytes(self.EncryptedVerifierHash)