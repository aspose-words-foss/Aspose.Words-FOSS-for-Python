from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto.biginteger import BigInteger
else:
    BigInteger = _lazy_import(globals(), 'BigInteger', 'aspose.foundation.crypto.biginteger', 'BigInteger')


class Rsa:
    def __init__(self, modulusBytes: list[int], exponentBytes: list[int]) -> None:
        self.mModulus: BigInteger = BigInteger(modulusBytes)
        self.mExponent: BigInteger = BigInteger(exponentBytes)

    @property
    def exponent(self) -> BigInteger:
        return self.mExponent

    @property
    def modulus(self) -> BigInteger:
        return self.mModulus