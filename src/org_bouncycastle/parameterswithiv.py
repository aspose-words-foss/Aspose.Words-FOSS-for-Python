"""Org.BouncyCastle.Crypto.Parameters.ParametersWithIV."""
from __future__ import annotations

from org_bouncycastle.icipherparameters import ICipherParameters
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class ParametersWithIV(ICipherParameters):

    def __init__(self, parameters: ICipherParameters, iv, iv_off: int | None = None,
                 iv_len: int | None = None) -> None:
        """ParametersWithIV(ICipherParameters, byte[] iv),
        ParametersWithIV(ICipherParameters, byte[] iv, int ivOff, int ivLen)."""
        if iv is None:
            raise ValueError("Value cannot be null.\nParameter name: iv")
        self._parameters = parameters
        self._iv = bytes(iv) if iv_off is None else _util.as_bytes(iv, iv_off, iv_len)

    def get_iv(self) -> bytearray:
        return bytearray(self._iv)

    @property
    def parameters(self) -> ICipherParameters:
        return self._parameters
