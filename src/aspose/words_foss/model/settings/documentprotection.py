from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.crypto import hashutil
    from aspose.words_foss.model.settings.passwordhash import PasswordHash
    from aspose.words_foss.model.document.protectiontype import ProtectionType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    PasswordHash = _lazy_import(globals(), 'PasswordHash', 'aspose.words_foss.model.settings.passwordhash', 'PasswordHash')
    ProtectionType = _lazy_import(globals(), 'ProtectionType', 'aspose.words_foss.model.document.protectiontype', 'ProtectionType')


class DocumentProtection:
    __max_password_length: int = 15
    __initial_codes: list[int] = [0xE1F0, 0x1D0F, 0xCC9C, 0x84C0, 0x110C, 0x0E10, 0xF1CE, 0x313E, 0x1872, 0xE139, 0xD40F, 0x84F9, 0x280C, 0xA96A, 0x4EC3]
    __encryption_matrix: list[list[int]] = [
    [44796, 19929, 39858, 10053, 20106, 40212, 10761],
    [31585, 63170, 64933, 60267, 50935, 40399, 11199],
    [17763, 35526, 1453, 2906, 5812, 11624, 23248], [885, 1770, 3540, 7080, 14160, 28320, 56640],
    [55369, 41139, 20807, 41614, 21821, 43642, 17621],
    [28485, 56970, 44341, 19019, 38038, 14605, 29210],
    [60195, 50791, 40175, 10751, 21502, 43004, 24537],
    [18387, 36774, 3949, 7898, 15796, 31592, 63184],
    [47201, 24803, 49606, 37805, 14203, 28406, 56812],
    [17824, 35648, 1697, 3394, 6788, 13576, 27152], [43601, 17539, 35078, 557, 1114, 2228, 4456],
    [30388, 60776, 51953, 34243, 7079, 14158, 28316],
    [14128, 28256, 56512, 43425, 17251, 34502, 7597], [13105, 26210, 52420, 35241, 883, 1766, 3532],
    [4129, 8258, 16516, 33032, 4657, 9314, 18628],
]

    def __init__(self) -> None:
        self.__edit = ProtectionType.NoProtection
        self.__enforcement = False
        self.__formatting = False
        self.__select_form_fields_only = False
        self.__auto_format_override = False
        self.__legacy_hash = 0
        self.__password_hash = PasswordHash()

    @property
    def auto_format_override(self) -> bool:
        return self.__auto_format_override

    @auto_format_override.setter
    def auto_format_override(self, value: bool) -> None:
        self.__auto_format_override = value

    @staticmethod
    def calculate_legacy_hash(password: str) -> int:
        # If password is empty, its hash code is 0.
        if not stringutil.has_chars(password):
            return 0x0

        # C# lengths and indexes count UTF-16 code units, so the password is taken as those.
        raw = password.encode("utf-16-le", "surrogatepass")
        units = [raw[i] | (raw[i + 1] << 8) for i in range(0, len(raw), 2)]

        # Truncate password to maximum significant length.
        if len(units) > DocumentProtection.__max_password_length:
            units = units[0:DocumentProtection.__max_password_length]

        n = len(units)

        pwd_bytes = [0] * n

        for i in range(n):
            # Take Unicode char from string.
            char_word = units[i]

            # Take low byte as significant byte.
            char_byte = char_word & 0xFF

            # If low byte is 0, then take high byte.
            if char_byte == 0:
                char_byte = (char_word >> 16) & 0xFF

            # Store char byte to password bytes array.
            pwd_bytes[i] = char_byte

        # Calculate high-order word of the key.
        key_hi = DocumentProtection.__initial_codes[n - 1]

        for i in range(n):
            encryption_row = DocumentProtection.__encryption_matrix[DocumentProtection.__max_password_length - n + i]
            b = pwd_bytes[i]

            for bit_index in range(7):
                if (b & 1) != 0:
                    key_hi ^= encryption_row[bit_index]

                b >>= 1

        # Calculate low-order word of the key.
        key_lo = 0

        for i in range(n - 1, -1, -1):
            key_lo = DocumentProtection.process_key_low(key_lo, pwd_bytes[i])

        key_lo = DocumentProtection.process_key_low(key_lo, n) ^ 0xCE4B

        result = (key_hi << 16) | (key_lo & 0xFFFF)

        # C# int is 32-bit signed: the shift may set the sign bit.
        return ((result + 2**31) & 0xFFFFFFFF) - 2**31

    def clone(self) -> DocumentProtection:
        lhs = copy.copy(self)
        lhs.__password_hash = self.__password_hash.clone()
        return lhs

    @property
    def edit(self) -> ProtectionType:
        return self.__edit

    @edit.setter
    def edit(self, value: ProtectionType) -> None:
        self.__edit = value

    @property
    def enforced_protection_type(self) -> ProtectionType:
        return self.__edit if self.__enforcement else ProtectionType.NoProtection

    @enforced_protection_type.setter
    def enforced_protection_type(self, value: ProtectionType) -> None:
        self.__edit = value
        # RK NoProtection cannot be enforced in MS Word and it we should really set enforcement
        # to false in this case so the selection in the protection combo box appears normally.
        self.__enforcement = self.__edit != ProtectionType.NoProtection

    @property
    def enforcement(self) -> bool:
        return self.__enforcement

    @enforcement.setter
    def enforcement(self, value: bool) -> None:
        self.__enforcement = value

    @property
    def formatting(self) -> bool:
        return self.__formatting

    @formatting.setter
    def formatting(self, value: bool) -> None:
        self.__formatting = value

    @property
    def legacy_hash(self) -> int:
        return self.__legacy_hash

    @legacy_hash.setter
    def legacy_hash(self, value: int) -> None:
        self.__legacy_hash = value

    @property
    def password_hash(self) -> PasswordHash:
        return self.__password_hash

    @staticmethod
    def process_key_low(keyLo: int, operand: int) -> int:
        return (((keyLo >> 14) & 0x0001) | ((keyLo << 1) & 0x7FFF)) ^ operand

    def protect(self, type: ProtectionType, password: str) -> None:
        self.enforced_protection_type = type
        self.__legacy_hash = DocumentProtection.calculate_legacy_hash(password)
        # Clear the DOCX hash, it will be calculated on demand.
        self.__password_hash.Hash = None

    def protect_old(self, type: ProtectionType) -> None:
        self.enforced_protection_type = type

        # When protecting a doc that does not have a password yet, assign some password hash.
        if (self.__edit != ProtectionType.NoProtection) and (self.__legacy_hash == 0) and self.__password_hash.is_empty:
            self.__legacy_hash = 0x56AE3201
            self.__password_hash.Hash = None

    @property
    def select_form_fields_only(self) -> bool:
        return self.__select_form_fields_only

    @select_form_fields_only.setter
    def select_form_fields_only(self, value: bool) -> None:
        self.__select_form_fields_only = value

    def unprotect(self) -> None:
        self.enforced_protection_type = ProtectionType.NoProtection

    def update_docx_hash(self) -> None:
        # Calculate DOCX hash on demand.
        if (self.__legacy_hash != 0) and self.__password_hash.is_empty:
            self.__password_hash.calculate_document_protection_hash(self.__legacy_hash, self.__password_hash)

    def validate_password(self, password: str) -> bool:
        legacy_hash = DocumentProtection.calculate_legacy_hash(password)
        # If the password is empty then the hash equals to 0 and the document shouldn't be unprotected.
        if legacy_hash == 0:
            return False

        hash_ = PasswordHash()
        # Calculate password hash only if it is already calculated for the document's password.
        # This means that input document is DOCX and does not have legacy hash, so we need to compare OOXML hash.
        if not self.__password_hash.is_empty:
            hash_.calculate_document_protection_hash(legacy_hash, self.__password_hash)

        result = (self.__legacy_hash == legacy_hash) or (
            not self.__password_hash.is_empty
            and not hash_.is_empty
            and (hashutil.get_sha_512_hash(self.__password_hash.Hash) == hashutil.get_sha_512_hash(hash_.Hash))
        )

        if result:
            return True

        # WORDSNET-12016 If above hash check is failed do additional try using another initial bytes generation method.
        if not self.__password_hash.is_empty:
            hash_.calculate_write_protection_hash(password, self.__password_hash)

        return (
            not self.__password_hash.is_empty
            and not hash_.is_empty
            and (hashutil.get_sha_512_hash(self.__password_hash.Hash) == hashutil.get_sha_512_hash(hash_.Hash))
        )