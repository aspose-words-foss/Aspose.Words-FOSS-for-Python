from __future__ import annotations
from aspose.foundation.fonts.tablecharacterreplacer import TableCharacterReplacer
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
else:
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')


class ControlCharacterReplacer(TableCharacterReplacer):
    __replacements: IntToIntDictionary

    @classmethod
    def _static_init(cls) -> None:
        replacements = IntToIntDictionary()
        cls.__replacements = replacements

        # Spaces
        replacements.add(0x2000, 0x0020)  # EN QUAD
        replacements.add(0x2001, 0x0020)  # EM QUAD
        replacements.add(0x2002, 0x0020)  # EN SPACE
        replacements.add(0x2003, 0x0020)  # EM SPACE
        replacements.add(0x2004, 0x0020)  # THREE-PER-EM SPACE
        replacements.add(0x2005, 0x0020)  # FOUR-PER-EM SPACE
        replacements.add(0x2006, 0x0020)  # SIX-PER-EM SPACE
        replacements.add(0x2007, 0x0020)  # FIGURE SPACE
        replacements.add(0x2008, 0x0020)  # PUNCTUATION SPACE
        replacements.add(0x2009, 0x0020)  # THIN SPACE
        replacements.add(0x200A, 0x0020)  # HAIR SPACE

    def __init__(self) -> None:
        super().__init__(ControlCharacterReplacer.__replacements)


ControlCharacterReplacer._static_init()