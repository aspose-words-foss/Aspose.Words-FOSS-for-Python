"""Org.BouncyCastle.Crypto.Parameters.ECPrivateKeyParameters."""
from __future__ import annotations

from org_bouncycastle.eckeyparameters import ECKeyParameters


class ECPrivateKeyParameters(ECKeyParameters):

    def __init__(self, *args) -> None:
        """ECPrivateKeyParameters(BigInteger d, ECDomainParameters parameters),
        ECPrivateKeyParameters(string algorithm, BigInteger d, ECDomainParameters parameters),
        ECPrivateKeyParameters(string algorithm, BigInteger d, DerObjectIdentifier publicKeyParamSet)."""
        if len(args) == 2:
            algorithm, d, parameters = "EC", args[0], args[1]
        elif len(args) == 3:
            algorithm, d, parameters = args
        else:
            raise TypeError("ECPrivateKeyParameters takes (d, parameters) or (algorithm, d, parameters)")
        super().__init__(algorithm, True, parameters)
        if d is None:
            raise ValueError("Value cannot be null.\nParameter name: d")
        self._d = d

    @property
    def d(self):
        return self._d

    def equals(self, obj) -> bool:
        return isinstance(obj, ECPrivateKeyParameters) and obj._d.equals(self._d) and super().equals(obj)

    def get_hash_code(self) -> int:
        return hash((self._d, super().get_hash_code()))
