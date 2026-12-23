"""Org.BouncyCastle.Crypto.Parameters.KeyParameter."""
from __future__ import annotations

from org_bouncycastle.icipherparameters import ICipherParameters
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class KeyParameter(ICipherParameters):

    def __init__(self, key, key_off: int | None = None, key_len: int | None = None) -> None:
        """KeyParameter(byte[] key), KeyParameter(byte[] key, int keyOff, int keyLen)."""
        if key is None:
            raise ValueError("Value cannot be null.\nParameter name: key")
        if key_off is None:
            self._key = bytes(key)
        else:
            if key_off < 0 or key_off > len(key):
                raise ValueError("Specified argument was out of the range of valid values.\n"
                                 "Parameter name: keyOff")
            if key_len < 0 or key_off + key_len > len(key):
                raise ValueError("Specified argument was out of the range of valid values.\n"
                                 "Parameter name: keyLen")
            self._key = _util.as_bytes(key, key_off, key_len)

    def get_key(self) -> bytearray:
        return bytearray(self._key)
