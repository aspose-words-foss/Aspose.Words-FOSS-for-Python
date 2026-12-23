"""Org.BouncyCastle.Math.BigInteger — an immutable arbitrary-length integer."""
from __future__ import annotations

import os

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


def _digit_value(ch: str) -> int:
    if "0" <= ch <= "9":
        return ord(ch) - 48
    if "a" <= ch <= "z":
        return ord(ch) - 87
    if "A" <= ch <= "Z":
        return ord(ch) - 55
    return 99


class BigInteger:
    """The number is stored as int; the API is that of BouncyCastle 1.7."""

    __slots__ = ("_value",)

    def __init__(self, *args) -> None:
        self._value = self._parse(args)

    @staticmethod
    def _parse(args) -> int:
        if len(args) == 1 and isinstance(args[0], BigInteger):
            return args[0]._value
        if len(args) == 1 and isinstance(args[0], int) and not isinstance(args[0], bool):
            return args[0]
        if len(args) in (1, 2) and isinstance(args[0], str):
            return BigInteger._parse_string(args[0], args[1] if len(args) == 2 else 10)
        if len(args) in (1, 3) and _util.is_array(args[0]):
            data = _util.as_bytes(*args)
            if len(data) == 0:
                raise ValueError("Zero length BigInteger")
            return int.from_bytes(data, "big", signed=True)
        if len(args) in (2, 4) and isinstance(args[0], int) and _util.is_array(args[1]):
            sign = args[0]
            magnitude = int.from_bytes(_util.as_bytes(*args[1:]), "big")
            if sign < -1 or sign > 1:
                raise ValueError("Invalid sign value")
            if sign == 0:
                if magnitude != 0:
                    raise ValueError("Zero sign must be zero magnitude")
                return 0
            return sign * magnitude
        if len(args) == 2 and isinstance(args[0], int) and not _util.is_array(args[1]):
            if args[0] < 0:
                raise ValueError("sizeInBits must be non-negative")
            return int.from_bytes(os.urandom((args[0] + 7) // 8), "big") >> ((8 - args[0] % 8) % 8)
        raise TypeError("no BigInteger constructor accepts " +
                        ", ".join(type(a).__name__ for a in args))

    @staticmethod
    def _parse_string(text: str, radix: int) -> int:
        if text is None:
            raise ValueError("Value cannot be null.")
        if len(text) == 0:
            raise ValueError("Zero length BigInteger")
        if radix not in (2, 8, 10, 16):
            raise ValueError("Only bases 2, 8, 10, or 16 allowed")
        body = text[1:] if text[0] == "-" else text
        if not body or any(_digit_value(c) >= radix for c in body):
            raise ValueError("Bad character in radix " + str(radix) + " string: " + text)
        return int(text, radix)

    @staticmethod
    def value_of(value: int) -> "BigInteger":
        return BigInteger(int(value))

    @staticmethod
    def _of(value: int) -> "BigInteger":
        result = object.__new__(BigInteger)
        result._value = value
        return result

    def to_int(self) -> int:
        """The value as a Python int — for the package's internal computations."""
        return self._value

    @property
    def sign_value(self) -> int:
        return (self._value > 0) - (self._value < 0)

    @property
    def bit_length(self) -> int:
        v = self._value
        return v.bit_length() if v >= 0 else (-v - 1).bit_length()

    @property
    def bit_count(self) -> int:
        v = self._value
        return bin(v).count("1") if v >= 0 else bin(-v - 1).count("1")

    @property
    def int_value(self) -> int:
        v = self._value & 0xFFFFFFFF
        return v - (1 << 32) if v & 0x80000000 else v

    @property
    def long_value(self) -> int:
        v = self._value & 0xFFFFFFFFFFFFFFFF
        return v - (1 << 64) if v & (1 << 63) else v

    def get_lowest_set_bit(self) -> int:
        v = self._value
        return -1 if v == 0 else (v & -v).bit_length() - 1

    def _to_byte_array(self, unsigned: bool) -> bytearray:
        v = self._value
        if v == 0:
            return bytearray() if unsigned else bytearray(1)
        n_bits = self.bit_length if (unsigned and v > 0) else self.bit_length + 1
        n_bytes = (n_bits + 7) // 8
        return bytearray((v % (1 << (8 * n_bytes))).to_bytes(n_bytes, "big"))

    def to_byte_array(self) -> bytearray:
        return self._to_byte_array(False)

    def to_byte_array_unsigned(self) -> bytearray:
        return self._to_byte_array(True)

    def to_string(self, radix: int = 10) -> str:
        if radix not in (2, 8, 10, 16):
            raise ValueError("Only bases 2, 8, 10, 16 are allowed")
        v = self._value
        if radix == 10:
            return str(v)
        digits = format(abs(v), {2: "b", 8: "o", 16: "x"}[radix])
        return ("-" if v < 0 else "") + digits

    def __str__(self) -> str:
        return str(self._value)

    def __repr__(self) -> str:
        return f"BigInteger({self._value})"

    def equals(self, other) -> bool:
        return isinstance(other, BigInteger) and other._value == self._value

    def __eq__(self, other) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return hash(self._value)

    def get_hash_code(self) -> int:
        return hash(self._value) & 0x7FFFFFFF

    def compare_to(self, other: "BigInteger") -> int:
        a, b = self._value, other._value
        return (a > b) - (a < b)

    def __lt__(self, other):
        return self._value < other._value

    def __le__(self, other):
        return self._value <= other._value

    def __gt__(self, other):
        return self._value > other._value

    def __ge__(self, other):
        return self._value >= other._value

    def abs(self) -> "BigInteger":
        return BigInteger._of(abs(self._value))

    def negate(self) -> "BigInteger":
        return BigInteger._of(-self._value)

    def add(self, value: "BigInteger") -> "BigInteger":
        return BigInteger._of(self._value + value._value)

    def subtract(self, value: "BigInteger") -> "BigInteger":
        return BigInteger._of(self._value - value._value)

    def multiply(self, value: "BigInteger") -> "BigInteger":
        return BigInteger._of(self._value * value._value)

    def divide(self, value: "BigInteger") -> "BigInteger":
        if value._value == 0:
            raise ArithmeticError("Division by zero error")
        q = abs(self._value) // abs(value._value)
        return BigInteger._of(q if (self._value < 0) == (value._value < 0) else -q)

    def remainder(self, value: "BigInteger") -> "BigInteger":
        if value._value == 0:
            raise ArithmeticError("Division by zero error")
        r = abs(self._value) % abs(value._value)
        return BigInteger._of(-r if self._value < 0 else r)

    def divide_and_remainder(self, value: "BigInteger") -> list:
        return [self.divide(value), self.remainder(value)]

    def mod(self, m: "BigInteger") -> "BigInteger":
        if m._value <= 0:
            raise ArithmeticError("Modulus must be positive")
        return BigInteger._of(self._value % m._value)

    def mod_inverse(self, m: "BigInteger") -> "BigInteger":
        if m._value <= 0:
            raise ArithmeticError("Modulus must be positive")
        try:
            return BigInteger._of(pow(self._value, -1, m._value))
        except ValueError:
            raise ArithmeticError("Numbers not relatively prime.") from None

    def mod_pow(self, e: "BigInteger", m: "BigInteger") -> "BigInteger":
        if m._value <= 0:
            raise ArithmeticError("Modulus must be positive")
        if e._value < 0:
            return BigInteger._of(pow(pow(self._value, -1, m._value), -e._value, m._value))
        return BigInteger._of(pow(self._value, e._value, m._value))

    def pow(self, exp: int) -> "BigInteger":
        if exp < 0:
            raise ArithmeticError("Negative exponent")
        return BigInteger._of(self._value ** exp)

    def gcd(self, value: "BigInteger") -> "BigInteger":
        import math
        return BigInteger._of(math.gcd(self._value, value._value))

    def max(self, value: "BigInteger") -> "BigInteger":
        return self if self._value >= value._value else value

    def min(self, value: "BigInteger") -> "BigInteger":
        return self if self._value <= value._value else value

    def shift_left(self, n: int) -> "BigInteger":
        return BigInteger._of(self._value << n if n >= 0 else self._value >> -n)

    def shift_right(self, n: int) -> "BigInteger":
        return BigInteger._of(self._value >> n if n >= 0 else self._value << -n)

    def test_bit(self, n: int) -> bool:
        if n < 0:
            raise ArithmeticError("Bit position must not be negative")
        return (self._value >> n) & 1 == 1

    def set_bit(self, n: int) -> "BigInteger":
        return BigInteger._of(self._value | (1 << n))

    def clear_bit(self, n: int) -> "BigInteger":
        return BigInteger._of(self._value & ~(1 << n))

    def flip_bit(self, n: int) -> "BigInteger":
        return BigInteger._of(self._value ^ (1 << n))

    def and_(self, value: "BigInteger") -> "BigInteger":
        return BigInteger._of(self._value & value._value)

    def or_(self, value: "BigInteger") -> "BigInteger":
        return BigInteger._of(self._value | value._value)

    def xor(self, value: "BigInteger") -> "BigInteger":
        return BigInteger._of(self._value ^ value._value)

    def not_(self) -> "BigInteger":
        return BigInteger._of(~self._value)


BigInteger.zero = BigInteger._of(0)
BigInteger.one = BigInteger._of(1)
BigInteger.two = BigInteger._of(2)
BigInteger.three = BigInteger._of(3)
BigInteger.ten = BigInteger._of(10)
