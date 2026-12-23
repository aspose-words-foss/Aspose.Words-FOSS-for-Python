"""Org.BouncyCastle.Crypto.IMac."""
from __future__ import annotations

import abc


class IMac(abc.ABC):

    @abc.abstractmethod
    def init(self, parameters) -> None:
        """Init(ICipherParameters parameters)."""

    @property
    @abc.abstractmethod
    def algorithm_name(self) -> str:
        """AlgorithmName."""

    @abc.abstractmethod
    def get_mac_size(self) -> int:
        """GetMacSize()."""

    @abc.abstractmethod
    def update(self, input: int) -> None:
        """Update(byte input)."""

    @abc.abstractmethod
    def block_update(self, input, in_off: int, len: int) -> None:
        """BlockUpdate(byte[] input, int inOff, int len)."""

    @abc.abstractmethod
    def do_final(self, output, out_off: int) -> int:
        """DoFinal(byte[] output, int outOff)."""

    @abc.abstractmethod
    def reset(self) -> None:
        """Reset()."""
