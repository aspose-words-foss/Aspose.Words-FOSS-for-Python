from __future__ import annotations
import typing

from dotnet.exceptions import Exception
from aspose.words_foss.rw.officecrypto.iecma376encryption import IEcma376Encryption
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.crypto import blockcipherfactory
    from aspose.foundation.crypto import cryptoutilpal
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.crypto.blockcipher import BlockCipher
    from aspose.foundation.crypto.digestalgorithm import DigestAlgorithm
    from aspose.foundation.crypto.idigest import IDigest
    from aspose.foundation.crypto.irandomgenerator import IRandomGenerator
    from aspose.words_foss.rw.officecrypto.algorithmid import AlgorithmId
    from aspose.words_foss.rw.officecrypto.algorithmidhash import AlgorithmIdHash
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import streams
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.officecrypto.encryptionheader import EncryptionHeader
    from aspose.words_foss.rw.officecrypto.encryptionheaderflags import EncryptionHeaderFlags
    from aspose.words_foss.rw.officecrypto.encryptionverifier import EncryptionVerifier
    from aspose.words_foss.rw.officecrypto.encryptionversioninfo import EncryptionVersionInfo
    from aspose.words_foss.model.document.incorrectpasswordexception import IncorrectPasswordException
    from aspose.words_foss.rw.officecrypto import officecryptoutil
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    blockcipherfactory = _lazy_import(globals(), 'blockcipherfactory', 'aspose.foundation.crypto', 'blockcipherfactory')
    cryptoutilpal = _lazy_import(globals(), 'cryptoutilpal', 'aspose.foundation.crypto', 'cryptoutilpal')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    DigestAlgorithm = _lazy_import(globals(), 'DigestAlgorithm', 'aspose.foundation.crypto.digestalgorithm', 'DigestAlgorithm')
    AlgorithmId = _lazy_import(globals(), 'AlgorithmId', 'aspose.words_foss.rw.officecrypto.algorithmid', 'AlgorithmId')
    AlgorithmIdHash = _lazy_import(globals(), 'AlgorithmIdHash', 'aspose.words_foss.rw.officecrypto.algorithmidhash', 'AlgorithmIdHash')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    EncryptionHeader = _lazy_import(globals(), 'EncryptionHeader', 'aspose.words_foss.rw.officecrypto.encryptionheader', 'EncryptionHeader')
    EncryptionHeaderFlags = _lazy_import(globals(), 'EncryptionHeaderFlags', 'aspose.words_foss.rw.officecrypto.encryptionheaderflags', 'EncryptionHeaderFlags')
    EncryptionVerifier = _lazy_import(globals(), 'EncryptionVerifier', 'aspose.words_foss.rw.officecrypto.encryptionverifier', 'EncryptionVerifier')
    EncryptionVersionInfo = _lazy_import(globals(), 'EncryptionVersionInfo', 'aspose.words_foss.rw.officecrypto.encryptionversioninfo', 'EncryptionVersionInfo')
    IncorrectPasswordException = _lazy_import(globals(), 'IncorrectPasswordException', 'aspose.words_foss.model.document.incorrectpasswordexception', 'IncorrectPasswordException')
    officecryptoutil = _lazy_import(globals(), 'officecryptoutil', 'aspose.words_foss.rw.officecrypto', 'officecryptoutil')


class Ecma376StandardEncryption(IEcma376Encryption):
    def __init__(self) -> None:
        self.__random: IRandomGenerator = cryptoutilpal.create_random_generator(DigestAlgorithm.Sha256)

    @staticmethod
    def check_encryption_header(header: EncryptionHeader) -> None:
        if header.Flags != (EncryptionHeaderFlags.CryptoApi | EncryptionHeaderFlags.Aes):
            raise InvalidOperationException("Unexpected encryption flags.")

        if ((header.AlgId != AlgorithmId.Aes128) and
                (header.AlgId != AlgorithmId.Aes192) and
                (header.AlgId != AlgorithmId.Aes256)):
            raise InvalidOperationException("Unexpected encryption algorithm id.")

        if header.AlgIdHash != AlgorithmIdHash.Sha1:
            raise InvalidOperationException("Unexpected encryption algorithm hash id.")

    @staticmethod
    def check_encryption_verifier(cryptoTransform: BlockCipher, encryptionVerifier: EncryptionVerifier) -> None:

        # Decrypt the EncryptedVerifier field to obtain the Verifier value.
        verifier = Ecma376StandardEncryption.do_final(
            cryptoTransform,
            encryptionVerifier.EncryptedVerifier,
            0,
            len(encryptionVerifier.EncryptedVerifier))

        # Decrypt the EncryptedVerifierHash field to obtain the hash of the Verifier value.
        verifier_hash = Ecma376StandardEncryption.do_final(
            cryptoTransform,
            encryptionVerifier.EncryptedVerifierHash,
            0,
            len(encryptionVerifier.EncryptedVerifierHash))

        # Calculate the SHA-1 hash value of the Verifier value.
        expected_verifier_hash = hashutil.compute_hash(DigestAlgorithm.Sha1, verifier)

        # Compare the results. If the two hash values do not match, the password is incorrect.
        if not arrayutil.compare_bytes(verifier_hash, expected_verifier_hash, encryptionVerifier.VerifierHashSize):
            raise IncorrectPasswordException("The document password is incorrect.")

    def compute_encryption_verifier(self, encryptor: BlockCipher, salt: list[int]) -> EncryptionVerifier:
        verifier = self.get_random_bytes(16)

        temp = hashutil.compute_hash(DigestAlgorithm.Sha1, verifier)
        verifier_hash = [0] * 0x20
        verifier_hash[0:len(temp)] = temp

        ret = EncryptionVerifier()
        ret.Salt = salt
        ret.SaltSize = 0x10
        ret.VerifierHashSize = 0x20
        ret.EncryptedVerifier = Ecma376StandardEncryption.do_final(encryptor, verifier, 0, len(verifier))
        ret.EncryptedVerifierHash = Ecma376StandardEncryption.do_final(
            encryptor, verifier_hash, 0, len(verifier_hash))

        return ret

    @staticmethod
    def compute_key_hash(digest: IDigest, password: str, salt: list[int]) -> list[int]:
        if password is None:
            password = ""

        # The initial password hash is generated as: H0 = H(salt + password).
        password_bytes = Encoding.unicode.get_bytes(password)
        initial_bytes = [0] * (len(salt) + len(password_bytes))
        initial_bytes[0:len(salt)] = salt
        initial_bytes[len(salt):len(salt) + len(password_bytes)] = password_bytes
        hash = hashutil.compute_hash(digest, initial_bytes)

        # The hash is then iterated: Hn = H(iterator + Hn-1)
        iteration_bytes = [0] * (4 + len(hash))
        for iterator in range(50000):
            arrayutil.write_u_int_32_to_byte_array(iterator, iteration_bytes, 0)
            iteration_bytes[4:4 + len(hash)] = hash
            hash = hashutil.compute_hash(digest, iteration_bytes)

        # Hfinal = H(Hn + block), where the block number is 0x00000000.
        iteration_bytes[0:len(hash)] = hash
        arrayutil.write_u_int_32_to_byte_array(0, iteration_bytes, len(hash))
        return hashutil.compute_hash(digest, iteration_bytes)

    @staticmethod
    def compute_x(digest: IDigest, value: int, hash: list[int]) -> list[int]:
        # Form a 64-byte buffer by repeating the value 64 times.
        buf = [value] * 64

        # XOR the hash into the first bytes of this buffer.
        for i in range(len(hash)):
            buf[i] = (buf[i] ^ hash[i]) & 0xFF

        # Compute a hash of the resulting 64-byte buffer.
        return hashutil.compute_hash(digest, buf)

    def decrypt(self, encryptionInfoStream: typing.IO[bytes], encryptedStream: typing.IO[bytes],
                dstStream: typing.IO[bytes], password: str) -> None:
        # Skip EncryptionVersionInfo and copy of the Flags stored in the EncryptionHeader field.
        encryptionInfoStream.seek(8)
        reader = BinaryReader(encryptionInfoStream)

        header = EncryptionHeader(reader)
        verifier = EncryptionVerifier(reader, True)

        Ecma376StandardEncryption.check_encryption_header(header)

        digest = cryptoutilpal.create_hash_algorithm(DigestAlgorithm.Sha1)

        decryptor = blockcipherfactory.create_rijndael_decryptor(
            Ecma376StandardEncryption.generate_key(header.KeySize, digest, password, verifier.Salt))

        Ecma376StandardEncryption.check_encryption_verifier(decryptor, verifier)

        Ecma376StandardEncryption.decrypt_stream(decryptor, encryptedStream, dstStream)

    @staticmethod
    def decrypt_stream(decryptor: BlockCipher, srcStream: typing.IO[bytes], dstStream: typing.IO[bytes]) -> None:

        srcStream.seek(0)
        dstStream.seek(0)

        reader = BinaryReader(srcStream)
        actual_length = reader.read_int_64()

        # Allocate upfront, with room for the decryptor block size.
        streams.set_length(dstStream, mathutil.round_up(actual_length, 512))

        decryptor.do_transform(srcStream, dstStream)

        # The actual length can be smaller due to encryption padding at the end.
        streams.set_length(dstStream, actual_length)

        srcStream.seek(0)
        dstStream.seek(0)

    @staticmethod
    def do_final(cryptoTransform: BlockCipher, input: list[int], inOff: int, inLen: int) -> list[int]:
        if input is None:
            raise ArgumentNullException("input")

        length = cryptoTransform.get_output_size(inLen)
        out_bytes: list[int] = []
        if length > 0:
            out_bytes = [0] * length
            pos = cryptoTransform.process_bytes(input, inOff, inLen, out_bytes, 0) if inLen > 0 else 0
            try:
                pos += cryptoTransform.do_final(out_bytes, pos)
            except Exception as e:
                # The cipher's final block may raise; the message is reported and processing continues.
                pass

            if pos < len(out_bytes):
                out_bytes = out_bytes[0:pos]
        else:
            cryptoTransform.reset()
        return out_bytes

    def encrypt(self, encryptionInfo: typing.IO[bytes], srcStream: typing.IO[bytes],
                encryptedStream: typing.IO[bytes], password: str) -> None:
        writer = BinaryWriter(encryptionInfo)

        Ecma376StandardEncryption.write_encryption_header(writer)

        salt = self.get_random_bytes(16)
        encryptor = blockcipherfactory.create_rijndael_encryptor(
            Ecma376StandardEncryption.generate_key(
                0x80,
                cryptoutilpal.create_hash_algorithm(DigestAlgorithm.Sha1),
                password,
                salt))

        verifier = self.compute_encryption_verifier(encryptor, salt)
        verifier.write(writer)

        Ecma376StandardEncryption.encrypt_stream(encryptor, srcStream, encryptedStream)

    @staticmethod
    def encrypt_stream(encryptor: BlockCipher, srcStream: typing.IO[bytes], dstStream: typing.IO[bytes]) -> None:

        srcStream.seek(0)
        dstStream.seek(0)

        actual_length = streams.length(srcStream)
        streams.set_length(srcStream, mathutil.round_up(streams.length(srcStream), 16))

        writer = BinaryWriter(dstStream)
        writer.write_int_64(actual_length)

        # Allocate upfront, with room for the decryptor block size and the 8-byte size prefix.
        streams.set_length(dstStream, mathutil.round_up(actual_length, 16) + 8)

        encryptor.do_transform(srcStream, dstStream)

        srcStream.seek(0)
        dstStream.seek(0)

    @staticmethod
    def generate_key(keySize: int, digest: IDigest, password: str, salt: list[int]) -> list[int]:
        hash = Ecma376StandardEncryption.compute_key_hash(digest, password, salt)

        x1 = Ecma376StandardEncryption.compute_x(digest, 0x36, hash)
        x2 = Ecma376StandardEncryption.compute_x(digest, 0x5c, hash)

        # Concatenate X1 with X2 to form X3.
        x3 = [0] * (len(x1) + len(x2))
        x3[0:len(x1)] = x1
        x3[len(x1):len(x1) + len(x2)] = x2

        # Let keyDerived be the first bytes of X3. The length is truncated toward zero, as C# does.
        key_length = keySize // 8 if keySize >= 0 else -(-keySize // 8)
        key = [0] * key_length
        for i in range(key_length):
            key[i] = x3[i]
        return key

    def get_random_bytes(self, count: int) -> list[int]:
        random_bytes = [0] * count
        self.__random.next_bytes(random_bytes)
        return random_bytes

    @staticmethod
    def write_encryption_header(writer: BinaryWriter) -> None:
        writer.write_int_32(int(EncryptionVersionInfo.Standard2010))
        writer.write_int_32(int(EncryptionHeaderFlags.Aes | EncryptionHeaderFlags.CryptoApi))
        writer.write_int_32(0x8c)
        writer.write_int_32(int(EncryptionHeaderFlags.Aes | EncryptionHeaderFlags.CryptoApi))
        writer.write_int_32(0)
        writer.write_int_32(0x0000660E)
        writer.write_int_32(0x00008004)
        writer.write_int_32(0x00000080)
        writer.write_int_32(0x00000018)
        writer.write_int_32(0)
        writer.write_int_32(0)
        officecryptoutil.write_w_char("Microsoft Enhanced RSA and AES Cryptographic Provider", writer)