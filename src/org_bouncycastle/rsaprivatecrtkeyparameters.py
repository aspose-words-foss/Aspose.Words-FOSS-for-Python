"""Org.BouncyCastle.Crypto.Parameters.RsaPrivateCrtKeyParameters."""
from __future__ import annotations

from org_bouncycastle.rsakeyparameters import RsaKeyParameters


class RsaPrivateCrtKeyParameters(RsaKeyParameters):

    def __init__(self, modulus, public_exponent, private_exponent, p, q, d_p, d_q, q_inv) -> None:
        """RsaPrivateCrtKeyParameters(modulus, publicExponent, privateExponent, p, q, dP, dQ, qInv)."""
        super().__init__(True, modulus, private_exponent)
        for value, description in ((public_exponent, "exponent"), (p, "P value"), (q, "Q value"),
                                   (d_p, "DP value"), (d_q, "DQ value"), (q_inv, "InverseQ value")):
            if value is None or value.sign_value <= 0:
                raise ValueError("Not a valid RSA " + description)
        self._e, self._p, self._q, self._dp, self._dq, self._q_inv = (
            public_exponent, p, q, d_p, d_q, q_inv)

    @property
    def public_exponent(self):
        return self._e

    @property
    def p(self):
        return self._p

    @property
    def q(self):
        return self._q

    @property
    def dp(self):
        return self._dp

    @property
    def dq(self):
        return self._dq

    @property
    def q_inv(self):
        return self._q_inv

    def equals(self, obj) -> bool:
        return (isinstance(obj, RsaPrivateCrtKeyParameters) and super().equals(obj)
                and obj._e.equals(self._e) and obj._p.equals(self._p) and obj._q.equals(self._q))

    def get_hash_code(self) -> int:
        return hash((self.modulus, self._e, self.exponent, self._p, self._q))
