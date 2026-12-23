"""Org.BouncyCastle.Crypto.Digests.MD2Digest."""
from __future__ import annotations

from Crypto.Hash import MD2

from org_bouncycastle._hashdigest import HashDigest
from org_bouncycastle.idigest import IDigest


class MD2Digest(HashDigest, IDigest):
    _NAME = "MD2"
    _FACTORY = staticmethod(MD2.new)
    _DIGEST_SIZE = 16
    _BYTE_LENGTH = 16
