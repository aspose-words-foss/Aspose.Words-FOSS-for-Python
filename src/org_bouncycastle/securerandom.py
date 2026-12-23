"""Org.BouncyCastle.Security.SecureRandom — a cryptographically strong generator on os.urandom."""
from __future__ import annotations

import os


class SecureRandom:

    def __init__(self, *args) -> None:
        """SecureRandom(), SecureRandom(byte[] seed), SecureRandom(IRandomGenerator generator)."""
        self._generator = None
        if len(args) == 1 and hasattr(args[0], "next_bytes"):
            self._generator = args[0]
        elif len(args) == 1 and args[0] is not None:
            self.set_seed(args[0])

    @staticmethod
    def get_seed(length: int) -> bytearray:
        """GetSeed(int length)."""
        return bytearray(os.urandom(length))

    def generate_seed(self, length: int) -> bytearray:
        return SecureRandom.get_seed(length)

    def set_seed(self, seed) -> None:
        if self._generator is not None:
            self._generator.add_seed_material(seed)

    def next_bytes(self, *args) -> None:
        """NextBytes(byte[] buf), NextBytes(byte[] buf, int off, int len)."""
        buf = args[0]
        off, length = (args[1], args[2]) if len(args) == 3 else (0, len(buf))
        if self._generator is not None:
            self._generator.next_bytes(buf, off, length)
        else:
            buf[off:off + length] = os.urandom(length)

    def next_int(self, *args) -> int:
        """NextInt() — a random int32; Next(), Next(max), Next(min, max) — non-negative."""
        data = bytearray(4)
        self.next_bytes(data)
        value = int.from_bytes(data, "big", signed=True)
        return value

    def next(self, *args) -> int:
        value = self.next_int() & 0x7FFFFFFF
        if len(args) == 0:
            return value
        if len(args) == 1:
            if args[0] < 0:
                raise ValueError("Cannot be negative\nParameter name: maxValue")
            return value % args[0] if args[0] else 0
        low, high = args
        if high < low:
            raise ValueError("maxValue cannot be less than minValue")
        return low + (value % (high - low) if high > low else 0)

    def next_long(self) -> int:
        data = bytearray(8)
        self.next_bytes(data)
        return int.from_bytes(data, "big", signed=True)

    def next_double(self) -> float:
        return (self.next_long() & ((1 << 53) - 1)) / float(1 << 53)
