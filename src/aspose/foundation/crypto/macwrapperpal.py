from __future__ import annotations
from aspose.foundation.crypto.imac import IMac
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from org_bouncycastle import KeyParameter
else:
    KeyParameter = _lazy_import(globals(), 'KeyParameter', 'org_bouncycastle', 'KeyParameter')


class MacWrapperPal(IMac):
    def __init__(self, mac: IMac) -> None:
        # Org.BouncyCastle.Crypto.IMac, the wrapped MAC; IMac here is the project interface
        self.__mac: IMac = mac

    def compute_hash(self, content: list[int]) -> list[int]:
        hash_ = [0] * self.__mac.get_mac_size()
        self.__mac.block_update(content, 0, len(content))
        self.__mac.do_final(hash_, 0)
        return hash_

    def init(self, key: list[int]) -> None:
        self.__mac.init(KeyParameter(key))

    @property
    def size(self) -> int:
        return self.__mac.get_mac_size()