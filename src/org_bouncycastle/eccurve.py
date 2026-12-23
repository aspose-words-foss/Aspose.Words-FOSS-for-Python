"""Org.BouncyCastle.Math.EC.ECCurve (a curve over a prime field) with ECFieldElement and ECPoint."""
from __future__ import annotations

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle.biginteger import BigInteger
else:
    BigInteger = _lazy_import(globals(), 'BigInteger', 'org_bouncycastle.biginteger', 'BigInteger')


class ECFieldElement:

    def __init__(self, q: int, x: int) -> None:
        self._q = q
        self._x = x % q

    def to_big_integer(self) -> BigInteger:
        return BigInteger(self._x)

    @property
    def field_name(self) -> str:
        return "Fp"

    @property
    def field_size(self) -> int:
        return self._q.bit_length()

    def get_encoded(self) -> bytearray:
        return bytearray(self._x.to_bytes((self._q.bit_length() + 7) // 8, "big"))

    def __eq__(self, other) -> bool:
        return isinstance(other, ECFieldElement) and (other._q, other._x) == (self._q, self._x)

    def __hash__(self) -> int:
        return hash((self._q, self._x))

    def __str__(self) -> str:
        return format(self._x, "x")


class ECPoint:

    def __init__(self, curve: "ECCurve", x: int | None, y: int | None) -> None:
        self._curve = curve
        self._xy = None if x is None else (x, y)

    @property
    def curve(self) -> "ECCurve":
        return self._curve

    @property
    def is_infinity(self) -> bool:
        return self._xy is None

    @property
    def affine_x_coord(self) -> ECFieldElement:
        return ECFieldElement(self._curve._q, self._xy[0])

    @property
    def affine_y_coord(self) -> ECFieldElement:
        return ECFieldElement(self._curve._q, self._xy[1])

    @property
    def x_coord(self) -> ECFieldElement:
        return self.affine_x_coord

    @property
    def y_coord(self) -> ECFieldElement:
        return self.affine_y_coord

    def normalize(self) -> "ECPoint":
        return self

    def multiply(self, k: BigInteger) -> "ECPoint":
        from org_bouncycastle import _ec
        xy = _ec.multiply(self._xy, k.to_int() % self._curve._n if self._curve._n else k.to_int(),
                          self._curve._a, self._curve._q)
        return ECPoint(self._curve, *(xy if xy else (None, None)))

    def add(self, other: "ECPoint") -> "ECPoint":
        from org_bouncycastle import _ec
        xy = _ec.add(self._xy, other._xy, self._curve._a, self._curve._q)
        return ECPoint(self._curve, *(xy if xy else (None, None)))

    def get_encoded(self, compressed: bool = False) -> bytearray:
        if self._xy is None:
            return bytearray(1)
        size = (self._curve._q.bit_length() + 7) // 8
        x, y = self._xy
        if compressed:
            return bytearray([0x03 if y & 1 else 0x02]) + bytearray(x.to_bytes(size, "big"))
        return bytearray([0x04]) + bytearray(x.to_bytes(size, "big") + y.to_bytes(size, "big"))

    def equals(self, other) -> bool:
        return isinstance(other, ECPoint) and other._xy == self._xy and other._curve.equals(self._curve)

    def __eq__(self, other) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return hash(self._xy)


class ECCurve:
    """The curve y^2 = x^3 + ax + b over GF(q) (FpCurve in BouncyCastle)."""

    def __init__(self, q, a, b, order=None, cofactor=None) -> None:
        """ECCurve(BigInteger q, BigInteger a, BigInteger b, BigInteger order, BigInteger cofactor)."""
        self._q = _int(q)
        self._a = _int(a) % self._q
        self._b = _int(b) % self._q
        self._n = _int(order) if order is not None else None
        self._h = _int(cofactor) if cofactor is not None else None
        self._name = None

    @property
    def field_size(self) -> int:
        return self._q.bit_length()

    @property
    def q(self) -> BigInteger:
        return BigInteger(self._q)

    @property
    def a(self) -> ECFieldElement:
        return ECFieldElement(self._q, self._a)

    @property
    def b(self) -> ECFieldElement:
        return ECFieldElement(self._q, self._b)

    @property
    def order(self) -> BigInteger | None:
        return None if self._n is None else BigInteger(self._n)

    @property
    def cofactor(self) -> BigInteger | None:
        return None if self._h is None else BigInteger(self._h)

    @property
    def infinity(self) -> ECPoint:
        return ECPoint(self, None, None)

    def create_point(self, x, y) -> ECPoint:
        return ECPoint(self, _int(x), _int(y))

    def validate_point(self, x, y) -> ECPoint:
        xi, yi = _int(x), _int(y)
        if (yi * yi - xi ** 3 - self._a * xi - self._b) % self._q != 0:
            raise ValueError("Invalid point coordinates")
        return ECPoint(self, xi, yi)

    def equals(self, other) -> bool:
        return isinstance(other, ECCurve) and (other._q, other._a, other._b) == (self._q, self._a, self._b)

    def __eq__(self, other) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return hash((self._q, self._a, self._b))


def _int(value) -> int:
    return value.to_int() if isinstance(value, BigInteger) else int(value)
