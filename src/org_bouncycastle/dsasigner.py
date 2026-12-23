"""Org.BouncyCastle.Crypto.Signers.DsaSigner — DSA per FIPS 186."""
from __future__ import annotations

import secrets

from org_bouncycastle.idsa import IDsa
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.biginteger import BigInteger
else:
    BigInteger = _lazy_import(globals(), 'BigInteger', 'org_bouncycastle.biginteger', 'BigInteger')


class DsaSigner(IDsa):

    def __init__(self) -> None:
        self._key = None

    @property
    def algorithm_name(self) -> str:
        return "DSA"

    def init(self, for_signing: bool, parameters) -> None:
        from org_bouncycastle.dsaprivatekeyparameters import DsaPrivateKeyParameters
        from org_bouncycastle.dsapublickeyparameters import DsaPublicKeyParameters
        from org_bouncycastle.securityexceptions import InvalidKeyException
        if type(parameters).__name__ == "ParametersWithRandom":
            parameters = parameters.parameters
        if for_signing:
            if not isinstance(parameters, DsaPrivateKeyParameters):
                raise InvalidKeyException("DSA private key required for signing")
        elif not isinstance(parameters, DsaPublicKeyParameters):
            raise InvalidKeyException("DSA public key required for verification")
        self._key = parameters

    @staticmethod
    def _calculate_e(n: int, message) -> int:
        length = min(len(message), n.bit_length() // 8)
        return int.from_bytes(bytes(message[:length]), "big")

    def generate_signature(self, message) -> list:
        params = self._key.parameters
        p, q, g = params.p.to_int(), params.q.to_int(), params.g.to_int()
        x = self._key.x.to_int()
        m = self._calculate_e(q, message)
        while True:
            k = 1 + secrets.randbelow(q - 1)
            r = pow(g, k, p) % q
            s = pow(k, -1, q) * (m + x * r) % q
            if r != 0 and s != 0:
                return [BigInteger(r), BigInteger(s)]

    def verify_signature(self, message, r, s) -> bool:
        params = self._key.parameters
        p, q, g = params.p.to_int(), params.q.to_int(), params.g.to_int()
        ri, si = r.to_int(), s.to_int()
        m = self._calculate_e(q, message)
        if ri <= 0 or q <= ri or si <= 0 or q <= si:
            return False
        w = pow(si, -1, q)
        u1, u2 = m * w % q, ri * w % q
        v = pow(g, u1, p) * pow(self._key.y.to_int(), u2, p) % p % q
        return v == ri
