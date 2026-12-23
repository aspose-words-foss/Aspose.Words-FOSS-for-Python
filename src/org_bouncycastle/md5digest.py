"""Org.BouncyCastle.Crypto.Digests.MD5Digest."""
from __future__ import annotations

from Crypto.Hash import MD5

from org_bouncycastle.generaldigest import GeneralDigest


class MD5Digest(GeneralDigest):
    _NAME = "MD5"
    _FACTORY = staticmethod(MD5.new)
    _DIGEST_SIZE = 16
