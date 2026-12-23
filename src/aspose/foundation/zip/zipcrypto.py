from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.zip.badpasswordexception import BadPasswordException
    from aspose.foundation.zip.sharedutilities import SharedUtilities
    from aspose.foundation.zip.crc32 import CRC32
    from aspose.foundation.common.zipexception import ZipException
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    BadPasswordException = _lazy_import(globals(), 'BadPasswordException', 'aspose.foundation.zip.badpasswordexception', 'BadPasswordException')
    SharedUtilities = _lazy_import(globals(), 'SharedUtilities', 'aspose.foundation.zip.sharedutilities', 'SharedUtilities')
    CRC32 = _lazy_import(globals(), 'CRC32', 'aspose.foundation.zip.crc32', 'CRC32')
    ZipException = _lazy_import(globals(), 'ZipException', 'aspose.foundation.common.zipexception', 'ZipException')


class ZipCrypto:
    def __init__(self) -> None:
        self.__keys: list[int] = [0x12345678, 0x23456789, 0x34567890]

    def decrypt_message(self, cipherText: list[int], length: int) -> list[int]:
        if cipherText is None:
            raise ZipException(
                "Cannot decrypt.",
                ArgumentException(
                    "Bad length during Decryption: cipherText must be non-null.",
                    "cipherText"))
        if length > len(cipherText):
            raise ZipException(
                "Cannot decrypt.",
                ArgumentException(
                    "Bad length during Decryption: the length parameter must be smaller than or equal to the size of the destination array.",
                    "length"))

        plain_text = [0] * length
        for i in range(length):
            c = (cipherText[i] ^ self.magic_byte) & 0xFF
            self.update_keys(c)
            plain_text[i] = c
        return plain_text

    def encrypt_message(self, plaintext: list[int], length: int) -> list[int]:
        if plaintext is None:
            raise ZipException(
                "Cannot encrypt.",
                ArgumentException(
                    "Bad length during Encryption: the plainText must be non-null.",
                    "plaintext"))
        if length > len(plaintext):
            raise ZipException(
                "Cannot encrypt.",
                ArgumentException(
                    "Bad length during Encryption: The length parameter must be smaller than or equal to the size of the destination array.",
                    "length"))

        cipher_text = [0] * length
        for i in range(length):
            c = plaintext[i]
            cipher_text[i] = (c ^ self.magic_byte) & 0xFF
            self.update_keys(c)
        return cipher_text

    @staticmethod
    def for_read(password: str, e: "ZipEntry") -> "ZipCrypto":
        from aspose.foundation.zip.zipentry import ZipEntry

        s = e._archiveStream
        e._WeakEncryptionHeader = [0] * 12
        eh = e._WeakEncryptionHeader
        z = ZipCrypto()

        if password is None:
            raise BadPasswordException("This entry requires a password.")

        z.init_cipher(password)

        ZipEntry.read_weak_encryption_header(s, eh)

        # Decrypt the header; this also advances the cipher's keys.
        decrypted_header = z.decrypt_message(eh, len(eh))

        # The last decrypted byte is the high byte of the CRC, or, when bit 3
        # of the flags is set, the high byte of the last-modified time.
        if decrypted_header[11] != ((e._Crc32 >> 24) & 0xFF):
            if (e._BitField & 0x0008) != 0x0008:
                raise BadPasswordException("The password did not match.")
            elif decrypted_header[11] != ((e._TimeBlob >> 8) & 0xFF):
                raise BadPasswordException("The password did not match.")
        return z

    @staticmethod
    def for_write(password: str) -> "ZipCrypto":
        z = ZipCrypto()
        if password is None:
            raise BadPasswordException("This entry requires a password.")
        z.init_cipher(password)
        return z

    def init_cipher(self, passphrase: str) -> None:
        p = SharedUtilities.string_to_byte_array(passphrase)
        # C# Length counts UTF-16 code units, not code points.
        units = sum(2 if ord(ch) > 0xFFFF else 1 for ch in passphrase)
        for i in range(units):
            self.update_keys(p[i])

    @property
    def magic_byte(self) -> int:
        t = (self.__keys[2] & 0xFFFF) | 2
        return ((t * (t ^ 1)) >> 8) & 0xFF

    def update_keys(self, byteValue: int) -> None:
        keys = self.__keys
        signed = ((keys[0] + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        keys[0] = CRC32.compute_crc_32(signed, byteValue) & 0xFFFFFFFF
        keys[1] = (keys[1] + (keys[0] & 0xFF)) & 0xFFFFFFFF
        keys[1] = (keys[1] * 0x08088405 + 1) & 0xFFFFFFFF
        signed = ((keys[2] + 0x80000000) & 0xFFFFFFFF) - 0x80000000
        keys[2] = CRC32.compute_crc_32(signed, (keys[1] >> 24) & 0xFF) & 0xFFFFFFFF