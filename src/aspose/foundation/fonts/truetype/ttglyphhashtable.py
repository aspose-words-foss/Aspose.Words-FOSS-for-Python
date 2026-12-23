from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.fonts.characterreplacerbase import CharacterReplacerBase
    from aspose.foundation.collections.auto.intlist import IntList
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.fonts.truetype.ttglyph import TTGlyph
else:
    IntList = _lazy_import(globals(), 'IntList', 'aspose.foundation.collections.auto.intlist', 'IntList')
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class TTGlyphHashtable:
    def __init__(self, numGlyphs: int) -> None:
        self.__replacers: list[CharacterReplacerBase] = []
        self.__char_map: IntToObjDictionary[TTGlyph] = IntToObjDictionary(numGlyphs)
        self.__glyphs: IntToObjDictionary[TTGlyph] = IntToObjDictionary(numGlyphs)
        self.__missing_glyph = None

    def add_char_code_mapping(self, charCode: int, glyphIndex: int) -> None:
        glyph = self.glyphs[glyphIndex]
        self.char_map[charCode] = glyph

        # Use first charcode assigned for the glyph.
        if glyph.char_code == 0:
            glyph.char_code = charCode

    def add_glyph(self, glyph: TTGlyph) -> None:
        self.glyphs[glyph.glyph_index] = glyph

    def char_code_to_glyph_id(self, charCode: int) -> int:
        return self.fetch_glyph_by_char_code(charCode).glyph_index

    @property
    def char_map(self) -> IntToObjDictionary[TTGlyph]:
        return self.__char_map

    @overload
    def contains_char_code(self, charCode: int, /) -> bool: ...
    @overload
    def contains_char_code(self, charCode: int, useCharacterReplacements: bool, /) -> bool: ...
    def contains_char_code(self, charCode: int, useCharacterReplacements: bool = ..., /) -> bool:
        if useCharacterReplacements is ...:
            useCharacterReplacements = True
        glyph = self.get_glyph_by_char_code(charCode) if useCharacterReplacements else self.char_map[charCode]
        return glyph is not None

    def fetch_glyph_by_char_code(self, charCode: int) -> TTGlyph:
        glyph = self.get_glyph_by_char_code(charCode)
        if glyph is not None:
            return glyph

        return self.missing_glyph

    def fetch_glyph_by_index(self, index: int) -> TTGlyph:
        result = self.get_glyph_by_index(index)
        return result if result is not None else self.missing_glyph

    def get_character_replacements(self, c: int) -> IntList:
        replacements = IntList()
        for replacer in self.__replacers:
            replacer.replace(c, replacements)

        return replacements

    def get_glyph_by_char_code(self, charCode: int) -> TTGlyph:
        # First try to find glyph for specified charCode.
        glyph = self.char_map[charCode]
        if glyph is not None:
            return glyph

        # If there is no glyph for the specified charCode then try to find glyph for the charCode replacements.
        characters = self.get_character_replacements(charCode)
        for i in range(characters.count):
            glyph = self.char_map[characters[i]]
            if glyph is not None:
                return glyph

        return None

    def get_glyph_by_index(self, index: int) -> TTGlyph:
        return self.glyphs[index]

    @property
    def glyphs(self) -> IntToObjDictionary[TTGlyph]:
        return self.__glyphs

    @property
    def missing_glyph(self) -> TTGlyph:
        return self.__missing_glyph

    @missing_glyph.setter
    def missing_glyph(self, value: TTGlyph) -> None:
        self.__missing_glyph = value

    @property
    def replacers(self) -> list[CharacterReplacerBase]:
        return self.__replacers

    @replacers.setter
    def replacers(self, value: list[CharacterReplacerBase]) -> None:
        self.__replacers = value