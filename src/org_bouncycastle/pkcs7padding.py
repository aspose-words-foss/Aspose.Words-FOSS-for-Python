"""Org.BouncyCastle.Crypto.Paddings.Pkcs7Padding."""
from __future__ import annotations

from org_bouncycastle.iblockcipherpadding import IBlockCipherPadding
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle._exceptions import InvalidCipherTextException
else:
    InvalidCipherTextException = _lazy_import(globals(), 'InvalidCipherTextException', 'org_bouncycastle._exceptions', 'InvalidCipherTextException')


class Pkcs7Padding(IBlockCipherPadding):

    def init(self, random) -> None:
        pass

    @property
    def padding_name(self) -> str:
        return "PKCS7"

    def add_padding(self, input, in_off: int) -> int:
        code = (len(input) - in_off) & 0xFF
        while in_off < len(input):
            input[in_off] = code
            in_off += 1
        return code

    def pad_count(self, input) -> int:
        count = input[len(input) - 1] & 0xFF
        if count < 1 or count > len(input):
            raise InvalidCipherTextException("pad block corrupted")
        for i in range(2, count + 1):
            if input[len(input) - i] != count:
                raise InvalidCipherTextException("pad block corrupted")
        return count
