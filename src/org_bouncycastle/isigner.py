"""Org.BouncyCastle.Crypto.ISigner."""
from __future__ import annotations

import abc


class ISigner(abc.ABC):

    @property
    @abc.abstractmethod
    def algorithm_name(self) -> str:
        """AlgorithmName."""

    @abc.abstractmethod
    def init(self, for_signing: bool, parameters) -> None:
        """Init(bool forSigning, ICipherParameters parameters)."""

    @abc.abstractmethod
    def update(self, input: int) -> None:
        """Update(byte input)."""

    @abc.abstractmethod
    def block_update(self, input, in_off: int, length: int) -> None:
        """BlockUpdate(byte[] input, int inOff, int length)."""

    @abc.abstractmethod
    def generate_signature(self) -> bytearray:
        """GenerateSignature()."""

    @abc.abstractmethod
    def verify_signature(self, signature) -> bool:
        """VerifySignature(byte[] signature)."""

    @abc.abstractmethod
    def reset(self) -> None:
        """Reset()."""
