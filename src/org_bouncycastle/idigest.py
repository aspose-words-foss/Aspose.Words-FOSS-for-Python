"""Org.BouncyCastle.Crypto.IDigest."""
from __future__ import annotations

import abc


class IDigest(abc.ABC):

    @property
    @abc.abstractmethod
    def algorithm_name(self) -> str:
        """AlgorithmName."""

    @abc.abstractmethod
    def get_digest_size(self) -> int:
        """GetDigestSize()."""

    @abc.abstractmethod
    def get_byte_length(self) -> int:
        """GetByteLength() — the size of the internal block."""

    @abc.abstractmethod
    def update(self, input: int) -> None:
        """Update(byte input)."""

    @abc.abstractmethod
    def block_update(self, input, in_off: int, length: int) -> None:
        """BlockUpdate(byte[] input, int inOff, int length)."""

    @abc.abstractmethod
    def do_final(self, output, out_off: int) -> int:
        """DoFinal(byte[] output, int outOff): writes the digest, resets the state."""

    @abc.abstractmethod
    def reset(self) -> None:
        """Reset()."""
