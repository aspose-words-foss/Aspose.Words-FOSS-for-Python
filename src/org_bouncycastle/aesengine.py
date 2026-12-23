"""Org.BouncyCastle.Crypto.Engines.AesEngine — one AES block."""
from __future__ import annotations

from Crypto.Cipher import AES

from org_bouncycastle.iblockcipher import IBlockCipher
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import _util
else:
    _util = _lazy_import(globals(), '_util', 'org_bouncycastle', '_util')


class AesEngine(IBlockCipher):
    BLOCK_SIZE = 16

    def __init__(self) -> None:
        self._cipher = None
        self._for_encryption = False

    @property
    def algorithm_name(self) -> str:
        return "AES"

    @property
    def is_partial_block_okay(self) -> bool:
        return False

    def init(self, for_encryption: bool, parameters) -> None:
        from org_bouncycastle.keyparameter import KeyParameter
        if not isinstance(parameters, KeyParameter):
            raise ValueError("invalid parameter passed to AES init - " + type(parameters).__name__)
        key = bytes(parameters.get_key())
        if len(key) not in (16, 24, 32):
            raise ValueError("Key length not 128/192/256 bits.")
        self._for_encryption = for_encryption
        self._cipher = AES.new(key, AES.MODE_ECB)

    def get_block_size(self) -> int:
        return self.BLOCK_SIZE

    def process_block(self, input, in_off: int, output, out_off: int) -> int:
        if self._cipher is None:
            raise RuntimeError("AES engine not initialised")
        _util.check_data_length(input, in_off, 16, "input buffer too short")
        _util.check_output_length(output, out_off, 16, "output buffer too short")
        block = bytes(input[in_off:in_off + 16])
        output[out_off:out_off + 16] = (self._cipher.encrypt(block) if self._for_encryption
                                        else self._cipher.decrypt(block))
        return 16

    def reset(self) -> None:
        pass
