"""Org.BouncyCastle.Crypto.IDsa."""
from __future__ import annotations

import abc


class IDsa(abc.ABC):

    @property
    @abc.abstractmethod
    def algorithm_name(self) -> str:
        """AlgorithmName."""

    @abc.abstractmethod
    def init(self, for_signing: bool, parameters) -> None:
        """Init(bool forSigning, ICipherParameters parameters)."""

    @abc.abstractmethod
    def generate_signature(self, message) -> list:
        """GenerateSignature(byte[] message) -> BigInteger[] {r, s}."""

    @abc.abstractmethod
    def verify_signature(self, message, r, s) -> bool:
        """VerifySignature(byte[] message, BigInteger r, BigInteger s)."""
