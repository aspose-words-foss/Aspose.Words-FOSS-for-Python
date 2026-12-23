"""Org.BouncyCastle.Crypto.Digests.GeneralDigest — the base of MD5, SHA-1, SHA-224, SHA-256."""
from __future__ import annotations

from org_bouncycastle._hashdigest import HashDigest
from org_bouncycastle.idigest import IDigest


class GeneralDigest(HashDigest, IDigest):
    _BYTE_LENGTH = 64
