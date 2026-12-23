from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.document.fixedcommandidentifier import FixedCommandIdentifier
    from aspose.words_foss.model.document.keymaptype import KeyMapType
else:
    FixedCommandIdentifier = _lazy_import(globals(), 'FixedCommandIdentifier', 'aspose.words_foss.model.document.fixedcommandidentifier', 'FixedCommandIdentifier')
    KeyMapType = _lazy_import(globals(), 'KeyMapType', 'aspose.words_foss.model.document.keymaptype', 'KeyMapType')


class KeyMap:
    def __init__(self) -> None:
        self.ChmPrimary: int = 0
        self.ChmSecondary: int = 0
        self.KcmPrimary: int = 0
        self.KcmSecondary: int = 0
        self.KeymapType: KeyMapType = KeyMapType.None_
        self.AllocatedCommandIndex: int = 0
        self.FixedCommandIdentifier: FixedCommandIdentifier = FixedCommandIdentifier.None_
        self.FixedCommandArgument: int = 0
        self.MacroName: str = None
        self.CharacterCode: int = 0