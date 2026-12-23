"""Org.BouncyCastle.Crypto.Macs.HMac — HMAC (RFC 2104) over any IDigest."""
from __future__ import annotations

from org_bouncycastle.imac import IMac
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')

IPAD = 0x36
OPAD = 0x5C


class HMac(IMac):

    def __init__(self, digest) -> None:
        """HMac(IDigest digest)."""
        self._digest = digest
        self._digest_size = digest.get_digest_size()
        self._block_length = digest.get_byte_length()
        self._input_pad = bytearray(self._block_length)
        self._output_buf = bytearray(self._block_length + self._digest_size)
        self._initialised = False

    @property
    def algorithm_name(self) -> str:
        return self._digest.algorithm_name + "/HMAC"

    def get_underlying_digest(self):
        return self._digest

    def init(self, parameters) -> None:
        from org_bouncycastle.keyparameter import KeyParameter
        if not isinstance(parameters, KeyParameter):
            raise ValueError("invalid parameter passed to HMac init - " + type(parameters).__name__)
        self._digest.reset()
        key = parameters.get_key()
        if len(key) > self._block_length:
            self._digest.block_update(key, 0, len(key))
            self._digest.do_final(self._input_pad, 0)
            key_length = self._digest_size
        else:
            self._input_pad[:len(key)] = key
            key_length = len(key)
        _util.clear(self._input_pad, key_length, self._block_length - key_length)
        self._output_buf[:self._block_length] = self._input_pad
        for i in range(self._block_length):
            self._input_pad[i] ^= IPAD
            self._output_buf[i] ^= OPAD
        self._digest.block_update(self._input_pad, 0, self._block_length)
        self._initialised = True

    def get_mac_size(self) -> int:
        return self._digest_size

    def update(self, input: int) -> None:
        self._digest.update(input)

    def block_update(self, input, in_off: int, len: int) -> None:
        self._digest.block_update(input, in_off, len)

    def do_final(self, output, out_off: int) -> int:
        self._digest.do_final(self._output_buf, self._block_length)
        self._digest.block_update(self._output_buf, 0, len(self._output_buf))
        length = self._digest.do_final(output, out_off)
        _util.clear(self._output_buf, self._block_length, self._digest_size)
        self._digest.block_update(self._input_pad, 0, self._block_length)
        return length

    def reset(self) -> None:
        self._digest.reset()
        if self._initialised:
            self._digest.block_update(self._input_pad, 0, self._block_length)
