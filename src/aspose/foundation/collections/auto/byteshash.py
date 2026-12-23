from __future__ import annotations

import uuid
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import digestalgorithm
    from aspose.foundation.crypto import hashutil
else:
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    digestalgorithm = _lazy_import(globals(), 'digestalgorithm', 'aspose.foundation.crypto', 'digestalgorithm')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')


class BytesHash:
    Empty: BytesHash

    @overload
    def __init__(self, bytes: list[int], /) -> None: ...
    @overload
    def __init__(self, bytes: list[int], offset: int, length: int, /) -> None: ...
    def __init__(self, bytes: list[int], offset: int = ..., length: int = ..., /) -> None:
        if offset is ...:
            # C#: this(bytes, 0, bytes.Length or 0)
            offset = 0
            length = 0 if bytes is None else len(bytes)
        # SHA512 = 64 length mHash
        hash_alg = cryptoutilpal.create_hash_algorithm(digestalgorithm.DigestAlgorithm.Sha512)
        if bytes is not None:
            digest = hashutil.compute_hash(hash_alg, bytes, offset, length)
        else:
            digest = BytesHash.Empty.__hash
        self.__hash: list[int] = digest
        self.__hash_code: int = BytesHash.calculate_hash_code(self.__hash)
        self.__guid: str = BytesHash.create_guid(self.__hash)

    @staticmethod
    def calculate_hash_code(a: list[int]) -> int:
        if a is None:
            return 0
        result = 1
        for element in a:
            # C# int arithmetic wraps at 32 bits
            result = (31 * result + element) & 0xFFFFFFFF
        if result >= 0x80000000:
            result -= 0x100000000
        return result

    @staticmethod
    def create_guid(hash: list[int]) -> str:
        b = [0] * 16
        i = 0
        j = 0
        while i < len(hash):
            b[j] = hash[i]
            i += 4
            j += 1
        # new Guid(b): the first three fields are little-endian, as bytes_le
        return str(uuid.UUID(bytes_le=bytes(b)))

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(k1: BytesHash, k2: BytesHash, /) -> bool: ...
    def equals(self, obj: object | BytesHash, k2: BytesHash = ..., /) -> bool:
        # x.equals(obj) and BytesHash.equals(k1, k2) share this def:
        # self is the first key, obj the other one.
        if not isinstance(self, BytesHash) or not isinstance(obj, BytesHash):
            return False
        # 1. check the hash code first
        if self.__hash_code != obj.__hash_code:
            return False
        # 2. then the hashes
        if len(self.__hash) != len(obj.__hash):
            return False
        for i in range(len(self.__hash)):
            if self.__hash[i] != obj.__hash[i]:
                return False
        return True

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        return self.__hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def to_guid_byte_array(self) -> list[int]:
        return list(uuid.UUID(self.__guid).bytes_le)

    @staticmethod
    def op_equality(left: BytesHash, right: BytesHash) -> bool:
        return BytesHash.equals(left, right)

    @staticmethod
    def op_inequality(left: BytesHash, right: BytesHash) -> bool:
        return not BytesHash.equals(left, right)


# Static field initializer: Empty = new BytesHash(new byte[0])
BytesHash.Empty = BytesHash([])