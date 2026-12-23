"""Org.BouncyCastle.Crypto.Digests.Sha256Digest."""
from __future__ import annotations

from Crypto.Hash import SHA256

from org_bouncycastle.generaldigest import GeneralDigest


class Sha256Digest(GeneralDigest):
    _NAME = "SHA-256"
    _FACTORY = staticmethod(SHA256.new)
    _DIGEST_SIZE = 32
