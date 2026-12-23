"""Org.BouncyCastle.Crypto.Signers.ECDsaSigner — ECDSA per X9.62."""
from __future__ import annotations

import secrets

from org_bouncycastle.idsa import IDsa
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _ec
    from org_bouncycastle.biginteger import BigInteger
else:
    _ec = _lazy_import(globals(), '_ec', 'org_bouncycastle', '_ec')
    BigInteger = _lazy_import(globals(), 'BigInteger', 'org_bouncycastle.biginteger', 'BigInteger')


class ECDsaSigner(IDsa):

    def __init__(self) -> None:
        self._key = None

    @property
    def algorithm_name(self) -> str:
        return "ECDSA"

    def init(self, for_signing: bool, parameters) -> None:
        from org_bouncycastle.ecprivatekeyparameters import ECPrivateKeyParameters
        from org_bouncycastle.ecpublickeyparameters import ECPublicKeyParameters
        from org_bouncycastle.securityexceptions import InvalidKeyException
        if type(parameters).__name__ == "ParametersWithRandom":
            parameters = parameters.parameters
        if for_signing:
            if not isinstance(parameters, ECPrivateKeyParameters):
                raise InvalidKeyException("EC private key required for signing")
        elif not isinstance(parameters, ECPublicKeyParameters):
            raise InvalidKeyException("EC public key required for verification")
        self._key = parameters

    @staticmethod
    def _calculate_e(n: int, message) -> int:
        message_bit_length = len(message) * 8
        e = int.from_bytes(bytes(message), "big")
        if n.bit_length() < message_bit_length:
            e >>= message_bit_length - n.bit_length()
        return e

    def generate_signature(self, message) -> list:
        domain = self._key.parameters
        curve = domain.curve
        n = domain.n.to_int()
        e = self._calculate_e(n, message)
        d = self._key.d.to_int()
        g = (domain.g.affine_x_coord.to_big_integer().to_int(),
             domain.g.affine_y_coord.to_big_integer().to_int())
        while True:
            k = 1 + secrets.randbelow(n - 1)
            point = _ec.multiply(g, k, curve._a, curve._q)
            r = point[0] % n
            if r == 0:
                continue
            s = pow(k, -1, n) * (e + d * r) % n
            if s != 0:
                return [BigInteger(r), BigInteger(s)]

    def verify_signature(self, message, r, s) -> bool:
        domain = self._key.parameters
        curve = domain.curve
        n = domain.n.to_int()
        ri, si = r.to_int(), s.to_int()
        if ri < 1 or si < 1 or ri >= n or si >= n:
            return False
        e = self._calculate_e(n, message)
        c = pow(si, -1, n)
        u1, u2 = e * c % n, ri * c % n
        g = (domain.g.affine_x_coord.to_big_integer().to_int(),
             domain.g.affine_y_coord.to_big_integer().to_int())
        q = self._key.q
        qxy = (q.affine_x_coord.to_big_integer().to_int(), q.affine_y_coord.to_big_integer().to_int())
        point = _ec.add(_ec.multiply(g, u1, curve._a, curve._q),
                        _ec.multiply(qxy, u2, curve._a, curve._q), curve._a, curve._q)
        return point is not None and point[0] % n == ri
