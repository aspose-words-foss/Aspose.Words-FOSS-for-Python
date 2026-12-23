"""Org.BouncyCastle.Crypto.Prng.IRandomGenerator."""
from __future__ import annotations

import abc


class IRandomGenerator(abc.ABC):

    @abc.abstractmethod
    def add_seed_material(self, seed) -> None:
        """AddSeedMaterial(byte[] seed); AddSeedMaterial(long seed)."""

    @abc.abstractmethod
    def next_bytes(self, *args) -> None:
        """NextBytes(byte[] bytes); NextBytes(byte[] bytes, int start, int len)."""
