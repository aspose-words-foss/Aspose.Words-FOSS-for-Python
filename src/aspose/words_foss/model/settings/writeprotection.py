from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.settings.passwordhash import PasswordHash
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    PasswordHash = _lazy_import(globals(), 'PasswordHash', 'aspose.words_foss.model.settings.passwordhash', 'PasswordHash')


class WriteProtection:
    def __init__(self) -> None:
        self.__read_only_recommended: bool = False
        self.__password: str = ""
        self.__password_hash: PasswordHash = PasswordHash()

    def clone(self) -> WriteProtection:
        lhs: WriteProtection = copy.copy(self)
        lhs.__password_hash = self.__password_hash.clone()
        return lhs

    def get_password(self) -> str:
        return self.__password

    @property
    def is_write_protected(self) -> bool:
        return stringutil.has_chars(self.__password) or not self.__password_hash.is_empty

    @property
    def password_hash(self) -> PasswordHash:
        return self.__password_hash

    @property
    def read_only_recommended(self) -> bool:
        return self.__read_only_recommended

    @read_only_recommended.setter
    def read_only_recommended(self, value: bool) -> None:
        self.__read_only_recommended = value

    def set_password(self, password: str) -> None:
        argumentutil.check_not_null(password, "password")

        # RK This is unfortunate, but we have to store write protection password as clear text
        # because that's what MS Word does in DOC files.
        self.__password = password

        # Clear the DOCX hash, it will be calculated on demand due to performance reasons.
        self.__password_hash.Hash = None

    def update_docx_hash(self) -> None:
        if stringutil.has_chars(self.__password) and self.__password_hash.is_empty:
            self.__password_hash.calculate_write_protection_hash(self.__password, self.__password_hash)

    def validate_password(self, password: str) -> bool:
        if stringutil.has_chars(password):
            if self.__password_hash.Hash is not None:
                hash_ = PasswordHash()
                hash_.calculate_write_protection_hash(password, self.__password_hash)

                return arrayutil.is_array_equal(self.__password_hash.Hash, hash_.Hash)
            else:
                return self.__password == password

        return False