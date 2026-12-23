"""Org.BouncyCastle.Crypto.Parameters.DsaPublicKeyParameters."""
from __future__ import annotations

from org_bouncycastle.dsakeyparameters import DsaKeyParameters


class DsaPublicKeyParameters(DsaKeyParameters):

    def __init__(self, y, parameters) -> None:
        """DsaPublicKeyParameters(BigInteger y, DsaParameters parameters)."""
        super().__init__(False, parameters)
        if y is None:
            raise ValueError("Value cannot be null.\nParameter name: y")
        if parameters is not None:
            p, q, yi = parameters.p.to_int(), parameters.q.to_int(), y.to_int()
            if yi < 2 or yi > p - 2 or pow(yi, q, p) != 1:
                raise ValueError("y value does not appear to be in correct group")
        self._y = y

    @property
    def y(self):
        return self._y

    def equals(self, obj) -> bool:
        return isinstance(obj, DsaPublicKeyParameters) and obj._y.equals(self._y) and super().equals(obj)

    def get_hash_code(self) -> int:
        return hash((self._y, super().get_hash_code()))
