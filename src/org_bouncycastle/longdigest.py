"""Org.BouncyCastle.Crypto.Digests.LongDigest — the base of SHA-384 and SHA-512."""
from __future__ import annotations

from org_bouncycastle._hashdigest import HashDigest
from org_bouncycastle.idigest import IDigest


class LongDigest(HashDigest, IDigest):
    _BYTE_LENGTH = 128
