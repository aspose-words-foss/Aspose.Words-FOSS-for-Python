"""Org.BouncyCastle.Crypto.Paddings.X923Padding."""
from __future__ import annotations

from org_bouncycastle.iblockcipherpadding import IBlockCipherPadding
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle._exceptions import InvalidCipherTextException
else:
    InvalidCipherTextException = _lazy_import(globals(), 'InvalidCipherTextException', 'org_bouncycastle._exceptions', 'InvalidCipherTextException')


class X923Padding(IBlockCipherPadding):

    def __init__(self) -> None:
        self._random = None

    def init(self, random) -> None:
        self._random = random

    @property
    def padding_name(self) -> str:
        return "X9.23"

    def add_padding(self, input, in_off: int) -> int:
        code = (len(input) - in_off) & 0xFF
        while in_off < len(input) - 1:
            input[in_off] = 0 if self._random is None else self._random.next_int() & 0xFF
            in_off += 1
        input[in_off] = code
        return code

    def pad_count(self, input) -> int:
        count = input[len(input) - 1] & 0xFF
        if count > len(input):
            raise InvalidCipherTextException("pad block corrupted")
        return count
