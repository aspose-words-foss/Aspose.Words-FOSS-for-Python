"""Org.BouncyCastle.Crypto.Digests.Sha224Digest."""
from __future__ import annotations

from Crypto.Hash import SHA224

from org_bouncycastle.generaldigest import GeneralDigest


class Sha224Digest(GeneralDigest):
    _NAME = "SHA-224"
    _FACTORY = staticmethod(SHA224.new)
    _DIGEST_SIZE = 28
