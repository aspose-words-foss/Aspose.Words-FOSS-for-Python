"""Org.BouncyCastle.Crypto.Engines.RijndaelEngine — Rijndael with a 128..256-bit block and key."""
from __future__ import annotations

from org_bouncycastle.iblockcipher import IBlockCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
    from org_bouncycastle._rijndael import Rijndael
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')
    Rijndael = _lazy_import(globals(), 'Rijndael', 'org_bouncycastle._rijndael', 'Rijndael')


class RijndaelEngine(IBlockCipher):

    def __init__(self, block_bits: int = 128) -> None:
        """RijndaelEngine(), RijndaelEngine(int blockBits)."""
        if block_bits not in (128, 160, 192, 224, 256):
            raise ValueError("unknown blocksize to Rijndael")
        self._block_bits = block_bits
        self._cipher = None
        self._for_encryption = False

    @property
    def algorithm_name(self) -> str:
        return "Rijndael"

    @property
    def is_partial_block_okay(self) -> bool:
        return False

    def init(self, for_encryption: bool, parameters) -> None:
        from org_bouncycastle.keyparameter import KeyParameter
        if not isinstance(parameters, KeyParameter):
            raise ValueError("invalid parameter passed to Rijndael init - " + type(parameters).__name__)
        key = bytes(parameters.get_key())
        if len(key) * 8 not in (128, 160, 192, 224, 256):
            raise ValueError("Key length not 128/160/192/224/256 bits.")
        self._cipher = Rijndael(key, self._block_bits // 8)
        self._for_encryption = for_encryption

    def get_block_size(self) -> int:
        return self._block_bits // 8

    def process_block(self, input, in_off: int, output, out_off: int) -> int:
        size = self._block_bits // 8
        if self._cipher is None:
            raise RuntimeError("Rijndael engine not initialised")
        _util.check_data_length(input, in_off, size, "input buffer too short")
        _util.check_output_length(output, out_off, size, "output buffer too short")
        block = bytes(input[in_off:in_off + size])
        output[out_off:out_off + size] = (self._cipher.encrypt(block) if self._for_encryption
                                          else self._cipher.decrypt(block))
        return size

    def reset(self) -> None:
        pass
