from __future__ import annotations

import typing
from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.rw.officecrypto.iecma376encryption import IEcma376Encryption
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.crypto import blockcipherfactory
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto.blockcipher import BlockCipher
    from aspose.foundation.crypto.idigest import IDigest
    from aspose.foundation.crypto.imac import IMac
    from aspose.foundation.io import streamutil
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.rw.officecrypto.encryptioninfo import EncryptionInfo
    from aspose.words_foss.model.document.filecorruptedexception import FileCorruptedException
    from aspose.words_foss.model.document.incorrectpasswordexception import IncorrectPasswordException
    from aspose.words_foss.rw.officecrypto.passwordkeyencryptor import PasswordKeyEncryptor
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    blockcipherfactory = _lazy_import(globals(), 'blockcipherfactory', 'aspose.foundation.crypto', 'blockcipherfactory')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    EncryptionInfo = _lazy_import(globals(), 'EncryptionInfo', 'aspose.words_foss.rw.officecrypto.encryptioninfo', 'EncryptionInfo')
    FileCorruptedException = _lazy_import(globals(), 'FileCorruptedException', 'aspose.words_foss.model.document.filecorruptedexception', 'FileCorruptedException')
    IncorrectPasswordException = _lazy_import(globals(), 'IncorrectPasswordException', 'aspose.words_foss.model.document.incorrectpasswordexception', 'IncorrectPasswordException')


class Ecma376AgileEncryption(IEcma376Encryption):
    __verifier_hash_input_block_key: list[int] = [0xFE, 0xA7, 0xD2, 0x76, 0x3B, 0x4B, 0x9E, 0x79]
    __verifier_hash_value_block_key: list[int] = [0xD7, 0xAA, 0x0F, 0x6D, 0x30, 0x61, 0x34, 0x4E]
    __key_value_block_key: list[int] = [0x14, 0x6E, 0x0B, 0xE7, 0xAB, 0xAC, 0xD0, 0xD6]
    __data_integrity_salt_block_key: list[int] = [0x5F, 0xB2, 0xAD, 0x01, 0x0C, 0xB9, 0xE1, 0xF6]
    __data_integrity_hmac_value_block_key: list[int] = [0xA0, 0x67, 0x7F, 0x02, 0xB2, 0x2C, 0x84, 0x33]

    def __init__(self) -> None:
        self.__encryption_info: EncryptionInfo = None
        self.__algorithm: BlockCipher = None
        self.__pke_hash_alg: IDigest = None
        self.__hash_alg: IDigest = None
        self.__agile_key: list[int] = None

    def compute_block_key(self, blockKey: list[int]) -> list[int]:
        return Ecma376AgileEncryption.compute_hash(
            self.__pke_hash_alg, self.__agile_key, blockKey, self.pke_data.key_bits >> 3, 0x36)

    @overload
    @staticmethod
    def compute_hash(hashAlg: IDigest, data: list[int], block: list[int], size: int, padding: int, /) -> list[int]: ...
    @overload
    @staticmethod
    def compute_hash(hashAlg: IDigest, data: list[int], block: list[int], /) -> list[int]: ...
    @overload
    @staticmethod
    def compute_hash(alg: IDigest, data: list[int], /) -> list[int]: ...
    @overload
    @staticmethod
    def compute_hash(keyDataHashAlg: IMac, encryptedStream: typing.IO[bytes], /) -> list[int]: ...
    @staticmethod
    def compute_hash(hashAlg: IDigest | IMac, data: list[int] | typing.IO[bytes], block: list[int] = ..., size: int = ..., padding: int = ..., /) -> list[int]:
        if size is not ...:
            return Ecma376AgileEncryption.pad(
                Ecma376AgileEncryption.compute_hash(hashAlg, data, block), size, padding)
        if block is not ...:
            array = list(data) + list(block)
            return Ecma376AgileEncryption.compute_hash(hashAlg, array)
        if isinstance(data, list):
            hashAlg.block_update(data, 0, len(data))
            digest = [0] * hashAlg.get_digest_size()
            hashAlg.do_final(digest, 0)
            return digest
        source = streamutil.copy_stream_to_byte_array(data)
        return hashAlg.compute_hash(source)

    def create_agile_key(self, password: str, salt: list[int], spinCount: int) -> list[int]:
        password_bytes = Encoding.unicode.get_bytes(password if password is not None else "")

        # H(0) = H(salt, password);
        hash_value = Ecma376AgileEncryption.compute_hash(self.__pke_hash_alg, salt, password_bytes)

        iteration_bytes = [0] * (len(hash_value) + 4)
        for i in range(spinCount):
            # Generate each hash in turn
            # H(n) = H(i, H(n-1))
            arrayutil.write_u_int_32_to_byte_array(i, iteration_bytes, 0)
            iteration_bytes[4:4 + len(hash_value)] = hash_value

            hash_value = Ecma376AgileEncryption.compute_hash(self.__pke_hash_alg, iteration_bytes)

        return hash_value

    @overload
    def decrypt(self, encryptionInfoStream: typing.IO[bytes], encryptedStream: typing.IO[bytes], stream: typing.IO[bytes], password: str, /) -> None: ...
    @overload
    def decrypt(self, keyBytes: list[int], ivBytes: list[int], sourceBytes: list[int], /) -> list[int]: ...
    def decrypt(self, encryptionInfoStream: typing.IO[bytes] | list[int], encryptedStream: typing.IO[bytes] | list[int], stream: typing.IO[bytes] | list[int], password: str = ..., /) -> None | list[int]:
        if password is ...:
            # Decrypt(byte[] keyBytes, byte[] ivBytes, byte[] sourceBytes)
            key_bytes = encryptionInfoStream
            iv_bytes = encryptedStream
            source_bytes = stream

            # Generate encryptor from the existing key bytes and initialization
            # vector. Key size will be defined based on the number of the key bytes.
            self.__algorithm = blockcipherfactory.create_rijndael_decryptor(
                self.pke_data.cipher_chaining, self.pke_data.block_size, key_bytes, iv_bytes)
            # Since at this point we don't know what the size of decrypted data
            # will be, allocate the buffer long enough to hold ciphertext;
            # plaintext is never longer than ciphertext.
            decrypted_bytes = [0] * len(source_bytes)
            offset = self.__algorithm.process_bytes_via_cipher_stream(
                source_bytes, 0, len(source_bytes), decrypted_bytes, 0)
            self.__algorithm.do_final(decrypted_bytes, offset)
            return decrypted_bytes

        # Skip EncryptionVersionInfo and copy of the Flags stored in the EncryptionHeader field.
        encryptionInfoStream.seek(8)
        reader = BinaryReader(encryptionInfoStream)

        self.__encryption_info = EncryptionInfo(reader)

        if self.pke_data.cipher_algorithm != "AES":
            raise InvalidOperationException("Unsupported cipher algorithm.")

        self.init_algorithms(password, self.pke_data.hash_algorithm, self.key_data.hash_algorithm)

        if not self.verify_password():
            raise IncorrectPasswordException("The document password is incorrect.")

        if not self.verify_integrity(encryptedStream):
            raise FileCorruptedException("The document integrity is failed.")

        decrypted_key_value = self.decrypt_with_block_key(
            self.pke_data.salt_value,
            self.pke_data.encrypted_key_value,
            Ecma376AgileEncryption.__key_value_block_key)

        self.decrypt_stream(encryptedStream, stream, decrypted_key_value)
        return None

    def decrypt_and_pad(self, keyBytes: list[int], ivBytes: list[int], sourceBytes: list[int], size: int, padding: int) -> list[int]:
        return Ecma376AgileEncryption.pad(self.decrypt(keyBytes, ivBytes, sourceBytes), size, padding)

    def decrypt_stream(self, srcStream: typing.IO[bytes], dstStream: typing.IO[bytes], decryptedKeyValue: list[int]) -> None:

        srcStream.seek(0)
        dstStream.seek(0)

        reader = BinaryReader(srcStream)
        actual_length = reader.read_int_64()

        # SPEED We know what the decrypted stream size will be, so let's allocate upfront to
        # save multiple allocations. But allocate a bit more to accommodate for decryptor block size.
        streams.set_length(dstStream, mathutil.round_up(actual_length, 512))

        segment = [0] * 4096

        segment_index = 0
        while srcStream.tell() < streams.length(srcStream):
            # (int) cast of a long remainder: keeps the low 32 bits.
            remaining = streams.length(srcStream) - srcStream.tell()
            segment_size = min(((remaining + 2 ** 31) & 0xFFFFFFFF) - 2 ** 31, 4096)
            streamutil.read(srcStream, segment, 0, segment_size)

            # BitConverter.GetBytes(segmentIndex): Int32, little-endian.
            iv = Ecma376AgileEncryption.compute_hash(
                self.__hash_alg,
                self.key_data.salt_value,
                list(segment_index.to_bytes(4, "little", signed=True)),
                self.key_data.block_size,
                0x36)
            decrypted_data = self.decrypt(decryptedKeyValue, iv, segment)

            streams.write(dstStream, decrypted_data, 0, segment_size)
            segment_index += 1

        # Set the actual length because it can be smaller due to encryption padding at the end.
        streams.set_length(dstStream, actual_length)
        dstStream.seek(0)

    def decrypt_with_block_key(self, ivBytes: list[int], sourceBytes: list[int], block: list[int]) -> list[int]:
        return self.decrypt(self.compute_block_key(block), ivBytes, sourceBytes)

    def encrypt(self, encryptionInfo: typing.IO[bytes], stream: typing.IO[bytes], encryptedStream: typing.IO[bytes], password: str) -> None:
        raise NotImplementedException()

    def init_algorithms(self, password: str, pkeHashName: str, hashName: str) -> None:
        self.__pke_hash_alg = cryptoutilpal.create_hash_algorithm(pkeHashName)
        self.__hash_alg = cryptoutilpal.create_hash_algorithm(hashName)
        self.__agile_key = self.create_agile_key(password, self.pke_data.salt_value, self.pke_data.spin_count)

    @property
    def key_data(self) -> EncryptionInfo:
        return self.__encryption_info

    @staticmethod
    def pad(data: list[int], size: int, padding: int) -> list[int]:
        new_data = [0] * size
        limit = min(size, len(data))
        for i in range(size):
            new_data[i] = data[i] if i < limit else padding
        return new_data

    @property
    def pke_data(self) -> PasswordKeyEncryptor:
        return self.__encryption_info.password_key_encryptor

    def verify_integrity(self, srcStream: typing.IO[bytes]) -> bool:
        salt = self.pke_data.salt_value
        key_salt = self.key_data.salt_value
        key_hash_size = self.key_data.hash_size
        key_block_size = self.key_data.block_size

        decrypted_key = self.decrypt_with_block_key(
            salt, self.pke_data.encrypted_key_value, Ecma376AgileEncryption.__key_value_block_key)
        iv_data_integrity_salt = Ecma376AgileEncryption.compute_hash(
            self.__hash_alg, key_salt, Ecma376AgileEncryption.__data_integrity_salt_block_key,
            key_block_size, 0x00)

        key_data_hash_alg = cryptoutilpal.create_h_mac(self.key_data.hash_algorithm)
        key_data_hash_alg.init(
            self.decrypt_and_pad(decrypted_key, iv_data_integrity_salt, self.key_data.encrypted_hmac_key,
                                 key_hash_size, 0x00))

        # TODO 0 RK new KeyParameter(DecryptAndPad(decryptedKey, ivDataIntegritySalt, KeyData.EncryptedHmacKey, keyHashSize, 0x00))
        data_integrity_hash = Ecma376AgileEncryption.compute_hash(key_data_hash_alg, srcStream)

        # Decrypt the hash generated by the encryptor.
        iv_data_integrity_hash = Ecma376AgileEncryption.compute_hash(
            self.__hash_alg, key_salt, Ecma376AgileEncryption.__data_integrity_hmac_value_block_key,
            key_block_size, 0x00)
        decrypted_data_integrity_hmac = self.decrypt_and_pad(
            decrypted_key, iv_data_integrity_hash, self.key_data.encrypted_hmac_value, key_hash_size, 0x00)

        return arrayutil.is_array_equal(data_integrity_hash, decrypted_data_integrity_hmac)

    def verify_password(self) -> bool:
        salt = self.pke_data.salt_value
        hash_size = self.pke_data.hash_size

        decrypted_hash = Ecma376AgileEncryption.pad(
            self.decrypt_with_block_key(
                salt, self.pke_data.encrypted_verifier_hash_value,
                Ecma376AgileEncryption.__verifier_hash_value_block_key),
            hash_size, 0x00)
        input_hash = Ecma376AgileEncryption.compute_hash(
            self.__pke_hash_alg,
            self.decrypt_with_block_key(
                salt, self.pke_data.encrypted_verifier_hash_input,
                Ecma376AgileEncryption.__verifier_hash_input_block_key))
        return arrayutil.is_array_equal(decrypted_hash, input_hash)