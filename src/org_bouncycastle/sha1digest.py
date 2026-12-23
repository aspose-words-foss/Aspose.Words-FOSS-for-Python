"""Org.BouncyCastle.Crypto.Digests.Sha1Digest."""
from __future__ import annotations

from Crypto.Hash import SHA1

from org_bouncycastle.generaldigest import GeneralDigest


class Sha1Digest(GeneralDigest):
    _NAME = "SHA-1"
    _FACTORY = staticmethod(SHA1.new)
    _DIGEST_SIZE = 20
