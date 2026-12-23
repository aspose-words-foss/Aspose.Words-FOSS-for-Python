"""Org.BouncyCastle.Crypto.Parameters.ECPublicKeyParameters."""
from __future__ import annotations

from org_bouncycastle.eckeyparameters import ECKeyParameters


class ECPublicKeyParameters(ECKeyParameters):

    def __init__(self, *args) -> None:
        """ECPublicKeyParameters(ECPoint q, ECDomainParameters parameters),
        ECPublicKeyParameters(string algorithm, ECPoint q, ECDomainParameters parameters)."""
        if len(args) == 2:
            algorithm, q, parameters = "EC", args[0], args[1]
        elif len(args) == 3:
            algorithm, q, parameters = args
        else:
            raise TypeError("ECPublicKeyParameters takes (q, parameters) or (algorithm, q, parameters)")
        super().__init__(algorithm, False, parameters)
        if q is None:
            raise ValueError("Value cannot be null.\nParameter name: q")
        self._q = q

    @property
    def q(self):
        return self._q

    def equals(self, obj) -> bool:
        return isinstance(obj, ECPublicKeyParameters) and obj._q.equals(self._q) and super().equals(obj)

    def get_hash_code(self) -> int:
        return hash((self._q, super().get_hash_code()))
