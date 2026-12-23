from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import bitutil
    from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
    from aspose.foundation.common import formatterpal
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from dotnet.encoding import Encoding
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    bitutil = _lazy_import(globals(), 'bitutil', 'aspose.foundation.base', 'bitutil')
    StringToIntBidirectionalMap = _lazy_import(globals(), 'StringToIntBidirectionalMap', 'aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap', 'StringToIntBidirectionalMap')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DigestAlgorithm = _lazy_import(globals(), 'DigestAlgorithm', 'aspose.foundation.crypto.digestalgorithm', 'DigestAlgorithm')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class PasswordHash:
    DefaultSalt: list[int] = [132, 138, 142, 151, 223, 100, 34, 191, 254, 55, 72, 114, 162, 241, 42, 237]
    DefaultSpinCount: int = 50000
    DefaultAlgorithmSid: int = 4
    UnusedAlgorithmSid: int = 15
    __block_size: int = 4
    __algorithm_sid_name_map: StringToIntBidirectionalMap

    def __init__(self) -> None:
        self.Hash: list[int] = None
        self.Salt: list[int] = None
        self.CryptAlgorithmSid: int = 0
        self.CryptSpinCount: int = 0

    @classmethod
    def _static_init(cls) -> None:
        cls.__algorithm_sid_name_map = StringToIntBidirectionalMap()
        cls.__algorithm_sid_name_map.add_entry("MD2", 1)
        cls.__algorithm_sid_name_map.add_entry("MD4", 2)
        cls.__algorithm_sid_name_map.add_entry("MD5", 3)
        cls.__algorithm_sid_name_map.add_entry("RIPEMD-128", 6)
        cls.__algorithm_sid_name_map.add_entry("RIPEMD-160", 7)
        cls.__algorithm_sid_name_map.add_entry("SHA-1", 4)
        cls.__algorithm_sid_name_map.add_entry("SHA-256", 12)
        cls.__algorithm_sid_name_map.add_entry("SHA-384", 13)
        cls.__algorithm_sid_name_map.add_entry("SHA-512", 14)
        # does not have corresponding ECMA-376 int, so map to unused now.
        cls.__algorithm_sid_name_map.add_entry("WHIRLPOOL", cls.UnusedAlgorithmSid)

    def calculate_document_protection_hash(self, legacyHash: int, passwordHash: PasswordHash) -> None:
        # We have to use algorithm, spin count and salt values specified inside document
        # to calculate correct hash.
        self.CryptAlgorithmSid = passwordHash.CryptAlgorithmSid if passwordHash.CryptAlgorithmSid > 0 else PasswordHash.DefaultAlgorithmSid
        # AW should to use value from the document file even it is zero.
        self.CryptSpinCount = PasswordHash.DefaultSpinCount if passwordHash.is_empty else passwordHash.CryptSpinCount
        self.Salt = passwordHash.Salt if passwordHash.Salt is not None else PasswordHash.DefaultSalt

        # We are going to have 16 bytes salt and 16 bytes of the legacy hash string.
        initial_bytes = [0] * 32
        for i, b in enumerate(self.Salt):
            initial_bytes[i] = b

        # Write 16 bytes legacy hash as a Unicode hex string representation of the 4-byte legacy hash.
        legacy_hash_string = formatterpal.int_to_str_x_8(bitutil.swap_int_32(legacyHash))
        legacy_hash_bytes = Encoding.unicode.get_bytes(legacy_hash_string)
        for i, b in enumerate(legacy_hash_bytes):
            initial_bytes[16 + i] = b

        # Cryptographic hashing algorithm SHA-512 (cryptAlgorithmSid 14) is used to compute the hash value.
        self.Hash = PasswordHash.calculate_docx_hash(self.CryptAlgorithmSid, initial_bytes, self.CryptSpinCount)

    @staticmethod
    def calculate_docx_hash(cryptAlgorithmSid: int, initialBytes: list[int], spinCount: int) -> list[int]:
        alg = DigestAlgorithm.Sha512 if cryptAlgorithmSid == PasswordHash.crypt_algorithm_sid_from_algorithm_name("SHA-512") else DigestAlgorithm.Sha1
        digest = cryptoutilpal.create_hash_algorithm(alg)

        digest_size = digest.get_digest_size()

        hash_bytes = hashutil.compute_hash(digest, initialBytes)

        # Hash length, followed by 4 bytes containing the number of the iteration
        iteration_bytes = [0] * (digest_size + PasswordHash.__block_size)
        for iteration_number in range(spinCount):
            for i, b in enumerate(hash_bytes):
                iteration_bytes[i] = b
            arrayutil.write_u_int_32_to_byte_array(iteration_number, iteration_bytes, digest_size)
            hash_bytes = hashutil.compute_hash(digest, iteration_bytes)

        return hash_bytes

    def calculate_write_protection_hash(self, password: str, passwordHash: PasswordHash) -> None:
        self.CryptAlgorithmSid = passwordHash.CryptAlgorithmSid if passwordHash.CryptAlgorithmSid > 0 else PasswordHash.DefaultAlgorithmSid
        self.CryptSpinCount = passwordHash.CryptSpinCount if passwordHash.CryptSpinCount > 0 else PasswordHash.DefaultSpinCount
        self.Salt = passwordHash.Salt if passwordHash.Salt is not None else PasswordHash.DefaultSalt

        # Build 16 bytes salt prepended to the password.
        password_bytes = Encoding.unicode.get_bytes(password)
        initial_bytes = [0] * (16 + len(password_bytes))
        for i, b in enumerate(self.Salt):
            initial_bytes[i] = b
        for i, b in enumerate(password_bytes):
            initial_bytes[16 + i] = b

        self.Hash = PasswordHash.calculate_docx_hash(self.CryptAlgorithmSid, initial_bytes, self.CryptSpinCount)

    def clone(self) -> PasswordHash:
        # Memberwise is enough at the moment.
        return copy.copy(self)

    @staticmethod
    def crypt_algorithm_name_from_sid(sid: int) -> str:
        return PasswordHash.__algorithm_sid_name_map.get_value(sid)

    @staticmethod
    def crypt_algorithm_sid_from_algorithm_name(name: str) -> int:
        return PasswordHash.__algorithm_sid_name_map.get_value(name, PasswordHash.UnusedAlgorithmSid)

    @property
    def is_empty(self) -> bool:
        return self.Hash is None


PasswordHash._static_init()