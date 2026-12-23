"""Org.BouncyCastle.Crypto.Digests.Sha512Digest."""
from __future__ import annotations

from Crypto.Hash import SHA512

from org_bouncycastle.longdigest import LongDigest


class Sha512Digest(LongDigest):
    _NAME = "SHA-512"
    _FACTORY = staticmethod(SHA512.new)
    _DIGEST_SIZE = 64
