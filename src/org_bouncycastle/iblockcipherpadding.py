"""Org.BouncyCastle.Crypto.Paddings.IBlockCipherPadding."""
from __future__ import annotations

import abc


class IBlockCipherPadding(abc.ABC):

    @abc.abstractmethod
    def init(self, random) -> None:
        """Init(SecureRandom random)."""

    @property
    @abc.abstractmethod
    def padding_name(self) -> str:
        """PaddingName."""

    @abc.abstractmethod
    def add_padding(self, input, in_off: int) -> int:
        """AddPadding(byte[] input, int inOff)."""

    @abc.abstractmethod
    def pad_count(self, input) -> int:
        """PadCount(byte[] input)."""
