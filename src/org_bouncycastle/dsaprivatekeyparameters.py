"""Org.BouncyCastle.Crypto.Parameters.DsaPrivateKeyParameters."""
from __future__ import annotations

from org_bouncycastle.dsakeyparameters import DsaKeyParameters


class DsaPrivateKeyParameters(DsaKeyParameters):

    def __init__(self, x, parameters) -> None:
        """DsaPrivateKeyParameters(BigInteger x, DsaParameters parameters)."""
        super().__init__(True, parameters)
        if x is None:
            raise ValueError("Value cannot be null.\nParameter name: x")
        self._x = x

    @property
    def x(self):
        return self._x

    def equals(self, obj) -> bool:
        return isinstance(obj, DsaPrivateKeyParameters) and obj._x.equals(self._x) and super().equals(obj)

    def get_hash_code(self) -> int:
        return hash((self._x, super().get_hash_code()))
