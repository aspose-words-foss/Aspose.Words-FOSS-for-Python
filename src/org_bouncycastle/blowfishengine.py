"""Org.BouncyCastle.Crypto.Engines.BlowfishEngine — one Blowfish block."""
from __future__ import annotations

from Crypto.Cipher import Blowfish

from org_bouncycastle.iblockcipher import IBlockCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class BlowfishEngine(IBlockCipher):
    BLOCK_SIZE = 8

    def __init__(self) -> None:
        self._cipher = None
        self._encrypting = False

    @property
    def algorithm_name(self) -> str:
        return "Blowfish"

    @property
    def is_partial_block_okay(self) -> bool:
        return False

    def init(self, for_encryption: bool, parameters) -> None:
        from org_bouncycastle.keyparameter import KeyParameter
        if not isinstance(parameters, KeyParameter):
            raise ValueError("invalid parameter passed to Blowfish init - " + type(parameters).__name__)
        key = bytes(parameters.get_key())
        if len(key) < 4 or len(key) > 56:
            raise ValueError("key length must be in range 32 to 448 bits")
        self._encrypting = for_encryption
        self._cipher = Blowfish.new(key, Blowfish.MODE_ECB)

    def get_block_size(self) -> int:
        return self.BLOCK_SIZE

    def process_block(self, input, in_off: int, output, out_off: int) -> int:
        if self._cipher is None:
            raise RuntimeError("Blowfish not initialised")
        _util.check_data_length(input, in_off, 8, "input buffer too short")
        _util.check_output_length(output, out_off, 8, "output buffer too short")
        block = bytes(input[in_off:in_off + 8])
        output[out_off:out_off + 8] = (self._cipher.encrypt(block) if self._encrypting
                                       else self._cipher.decrypt(block))
        return 8

    def reset(self) -> None:
        pass
