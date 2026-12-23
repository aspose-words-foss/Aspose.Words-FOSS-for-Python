"""Org.BouncyCastle.Crypto.Parameters.ECDomainParameters."""
from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.biginteger import BigInteger
    from org_bouncycastle.eccurve import ECCurve
    from org_bouncycastle.eccurve import ECPoint
else:
    BigInteger = _lazy_import(globals(), 'BigInteger', 'org_bouncycastle.biginteger', 'BigInteger')
    ECCurve = _lazy_import(globals(), 'ECCurve', 'org_bouncycastle.eccurve', 'ECCurve')


class ECDomainParameters:

    def __init__(self, curve: ECCurve, g: ECPoint, n: BigInteger, h: BigInteger | None = None,
                 seed=None) -> None:
        """ECDomainParameters(ECCurve curve, ECPoint g, BigInteger n[, BigInteger h[, byte[] seed]])."""
        if curve is None:
            raise ValueError("Value cannot be null.\nParameter name: curve")
        if g is None:
            raise ValueError("Value cannot be null.\nParameter name: g")
        if n is None:
            raise ValueError("Value cannot be null.\nParameter name: n")
        self._curve = curve
        self._g = g
        self._n = n
        self._h = h if h is not None else BigInteger.one
        self._seed = None if seed is None else bytes(seed)
        self._name = None

    @staticmethod
    def from_name(name: str) -> "ECDomainParameters":
        """Parameters of a named curve (secp256r1, secp384r1, secp521r1, secp256k1)."""
        from org_bouncycastle import _ec
        spec = _ec.NAMED_CURVES.get(name)
        if spec is None:
            raise NotImplementedError("EC curve " + name + " is not supported by this package; "
                                      "supported: " + ", ".join(sorted(_ec.NAMED_CURVES)))
        curve = ECCurve(spec["p"], spec["a"], spec["b"], spec["n"], 1)
        curve._name = name
        result = ECDomainParameters(curve, curve.create_point(spec["gx"], spec["gy"]),
                                    BigInteger(spec["n"]), BigInteger.one)
        result._name = name
        return result

    @property
    def curve(self) -> ECCurve:
        return self._curve

    @property
    def g(self) -> ECPoint:
        return self._g

    @property
    def n(self) -> BigInteger:
        return self._n

    @property
    def h(self) -> BigInteger:
        return self._h

    def get_seed(self):
        return None if self._seed is None else bytearray(self._seed)

    def equals(self, other) -> bool:
        return (isinstance(other, ECDomainParameters) and self._curve.equals(other._curve)
                and self._g.equals(other._g) and self._n.equals(other._n) and self._h.equals(other._h))

    def __eq__(self, other) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return hash((self._curve, self._n))
