"""Org.BouncyCastle.Crypto.IBlockCipher."""
from __future__ import annotations

import abc


class IBlockCipher(abc.ABC):

    @property
    @abc.abstractmethod
    def algorithm_name(self) -> str:
        """AlgorithmName."""

    @abc.abstractmethod
    def init(self, for_encryption: bool, parameters) -> None:
        """Init(bool forEncryption, ICipherParameters parameters)."""

    @abc.abstractmethod
    def get_block_size(self) -> int:
        """GetBlockSize()."""

    @property
    @abc.abstractmethod
    def is_partial_block_okay(self) -> bool:
        """IsPartialBlockOkay."""

    @abc.abstractmethod
    def process_block(self, input, in_off: int, output, out_off: int) -> int:
        """ProcessBlock(byte[] input, int inOff, byte[] output, int outOff)."""

    @abc.abstractmethod
    def reset(self) -> None:
        """Reset()."""
