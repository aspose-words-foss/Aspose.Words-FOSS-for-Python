"""Org.BouncyCastle.Crypto.Parameters.DsaParameters."""
from __future__ import annotations

from org_bouncycastle.icipherparameters import ICipherParameters


class DsaParameters(ICipherParameters):

    def __init__(self, p, q, g, parameters=None) -> None:
        """DsaParameters(BigInteger p, BigInteger q, BigInteger g[, DsaValidationParameters])."""
        for value, name in ((p, "p"), (q, "q"), (g, "g")):
            if value is None:
                raise ValueError("Value cannot be null.\nParameter name: " + name)
        self._p, self._q, self._g = p, q, g
        self._validation = parameters

    @property
    def p(self):
        return self._p

    @property
    def q(self):
        return self._q

    @property
    def g(self):
        return self._g

    @property
    def validation_parameters(self):
        return self._validation

    def equals(self, obj) -> bool:
        return (isinstance(obj, DsaParameters) and obj._p.equals(self._p)
                and obj._q.equals(self._q) and obj._g.equals(self._g))

    def __eq__(self, obj) -> bool:
        return self.equals(obj)

    def get_hash_code(self) -> int:
        return hash((self._p, self._q, self._g))

    def __hash__(self) -> int:
        return self.get_hash_code()
