from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.intlist import IntList


class CharacterReplacerBase:
    def replace(self, charCode: int, replacements: IntList) -> None:
        raise NotImplementedError