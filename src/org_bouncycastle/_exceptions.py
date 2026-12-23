"""BouncyCastle exceptions that the package's types raise.

Mapping of .NET system exceptions that BouncyCastle itself raises:
ArgumentException and FormatException -> ValueError, ArgumentNullException -> ValueError,
InvalidOperationException -> RuntimeError, IOException -> OSError.
"""
from __future__ import annotations


class CryptoException(Exception):
    """Org.BouncyCastle.Crypto.CryptoException."""


class DataLengthException(CryptoException):
    """Org.BouncyCastle.Crypto.DataLengthException."""


class OutputLengthException(DataLengthException):
    """Org.BouncyCastle.Crypto.OutputLengthException."""


class InvalidCipherTextException(CryptoException):
    """Org.BouncyCastle.Crypto.InvalidCipherTextException."""
