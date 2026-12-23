"""Org.BouncyCastle.Utilities.Encoders.Base64."""
from __future__ import annotations

import base64 as _b64
import binascii

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class Base64:

    @staticmethod
    def to_base64_string(data, off: int = 0, length: int | None = None) -> str:
        return _b64.b64encode(_util.as_bytes(data, off, length)).decode("ascii")

    @staticmethod
    def encode(data, off: int = 0, length: int | None = None) -> bytearray:
        """Encode(byte[] data), Encode(byte[] data, int off, int length)."""
        return bytearray(_b64.b64encode(_util.as_bytes(data, off, length)))

    @staticmethod
    def decode(data) -> bytearray:
        """Decode(byte[] data), Decode(string data): whitespace characters are skipped."""
        if isinstance(data, str):
            raw = data.encode("latin-1")
        else:
            raw = bytes(data)
        cleaned = bytes(b for b in raw if b not in b" \t\r\n")
        try:
            return bytearray(_b64.b64decode(cleaned, validate=True))
        except (binascii.Error, ValueError) as e:
            raise OSError("unable to decode base64 data: " + str(e)) from e
