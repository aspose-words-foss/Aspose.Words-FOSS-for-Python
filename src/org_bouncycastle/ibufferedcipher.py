"""Org.BouncyCastle.Crypto.IBufferedCipher."""
from __future__ import annotations

import abc


class IBufferedCipher(abc.ABC):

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

    @abc.abstractmethod
    def get_output_size(self, input_len: int) -> int:
        """GetOutputSize(int inputLen)."""

    @abc.abstractmethod
    def get_update_output_size(self, input_len: int) -> int:
        """GetUpdateOutputSize(int inputLen)."""

    @abc.abstractmethod
    def process_byte(self, *args):
        """ProcessByte(byte input) -> byte[]; ProcessByte(byte input, byte[] output, int outOff) -> int."""

    @abc.abstractmethod
    def process_bytes(self, *args):
        """ProcessBytes(byte[] input) -> byte[];
        ProcessBytes(byte[] input, int inOff, int length) -> byte[];
        ProcessBytes(byte[] input, byte[] output, int outOff) -> int;
        ProcessBytes(byte[] input, int inOff, int length, byte[] output, int outOff) -> int."""

    @abc.abstractmethod
    def do_final(self, *args):
        """DoFinal() -> byte[]; DoFinal(byte[] input) -> byte[];
        DoFinal(byte[] input, int inOff, int length) -> byte[];
        DoFinal(byte[] output, int outOff) -> int;
        DoFinal(byte[] input, byte[] output, int outOff) -> int;
        DoFinal(byte[] input, int inOff, int length, byte[] output, int outOff) -> int."""

    @abc.abstractmethod
    def reset(self) -> None:
        """Reset()."""
