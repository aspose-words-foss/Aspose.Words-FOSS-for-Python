"""Org.BouncyCastle.Crypto.Digests.Sha384Digest."""
from __future__ import annotations

from Crypto.Hash import SHA384

from org_bouncycastle.longdigest import LongDigest


class Sha384Digest(LongDigest):
    _NAME = "SHA-384"
    _FACTORY = staticmethod(SHA384.new)
    _DIGEST_SIZE = 48
