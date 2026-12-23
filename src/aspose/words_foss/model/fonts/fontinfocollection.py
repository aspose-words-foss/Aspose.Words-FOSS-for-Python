from __future__ import annotations

from collections.abc import Iterator
from collections.abc import Set as ISetGeneric
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.stringtointdictionary import StringToIntDictionary
    from dotnet.collections import SortedList
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.settings.docpr import DocPr
    from aspose.words_foss.model.fonts.fontinfo import FontInfo
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringToIntDictionary = _lazy_import(globals(), 'StringToIntDictionary', 'aspose.foundation.collections.auto.stringtointdictionary', 'StringToIntDictionary')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FontInfo = _lazy_import(globals(), 'FontInfo', 'aspose.words_foss.model.fonts.fontinfo', 'FontInfo')


class FontInfoCollection:
    def __init__(self) -> None:
        self.__embed_true_type_fonts = False
        self.__embed_system_fonts = False
        self.__save_subset_fonts = False
        self.clear()

    def add_new_fonts(self, newFontNames: list[str]) -> None:
        for font_name in newFontNames:
            self.merge(FontInfo(font_name))

    def clear(self) -> None:
        self.__items = []
        self.__external_code_to_font_name = []
        self.__font_name_to_item_index = StringToIntDictionary(False)
        self.__font_alt_name_to_item_index = StringToIntDictionary(False)

    def clone(self) -> FontInfoCollection:
        lhs = FontInfoCollection()
        lhs.update_embed_font_options(self)
        lhs.merge(self)
        return lhs

    def clone_without_embedded_fonts(self) -> FontInfoCollection:
        lhs = self.clone()
        lhs.remove_embedded_fonts()
        return lhs

    def code_to_name(self, fontCode: int) -> str:
        # RK If we have an empty font table, we should create a default font.
        if len(self.__items) == 0:
            self.merge(FontInfo("Times New Roman"))

        # RK Make the font code valid index.
        if fontCode < 0 or fontCode >= len(self.__external_code_to_font_name):
            fontCode = 0

        return self.__external_code_to_font_name[fontCode]

    def contains(self, name: str) -> bool:
        return self.__font_name_to_item_index.contains_key(name)

    @property
    def count(self) -> int:
        return len(self.__items)

    @property
    def embed_system_fonts(self) -> bool:
        return self.__embed_system_fonts

    @embed_system_fonts.setter
    def embed_system_fonts(self, value: bool) -> None:
        self.__embed_system_fonts = value

    @property
    def embed_true_type_fonts(self) -> bool:
        return self.__embed_true_type_fonts

    @embed_true_type_fonts.setter
    def embed_true_type_fonts(self, value: bool) -> None:
        self.__embed_true_type_fonts = value

    def find_new_and_used_existing_fonts(self, usedFontNames: ISetGeneric[str], newFontNames: list[str], validFontIndexes: SortedList[int, int]) -> None:
        # RK Have to sort font names first because otherwise they will affect golds on Java.
        sorted_font_names: list[str] = []
        for font_name in usedFontNames:
            sorted_font_names.append(font_name)
        sorted_font_names.sort()

        for font_name in sorted_font_names:
            font_index = self.__font_name_to_item_index[font_name]
            if StringToIntDictionary.is_null_substitute(font_index):
                font_index = self.__font_alt_name_to_item_index[font_name]

            if StringToIntDictionary.is_null_substitute(font_index):
                newFontNames.append(font_name)
            elif not validFontIndexes.contains_key(font_index):
                validFontIndexes.add(font_index, 0)

    def get_enumerator(self) -> Iterator[FontInfo]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[FontInfo]:
        return iter(self.get_enumerator())

    def has_embedded_fonts(self) -> bool:
        for font_info in self:
            if font_info.has_embedded_fonts:
                return True

        return False

    @overload
    def merge(self, fontInfo: FontInfo, /) -> int: ...
    @overload
    def merge(self, srcFontInfoCollection: FontInfoCollection, /) -> None: ...
    def merge(self, fontInfo: FontInfo | FontInfoCollection, /) -> int | None:
        if isinstance(fontInfo, FontInfoCollection):
            for src_font_info in fontInfo:
                self.merge(src_font_info)
            return None

        font_index = 0

        if self.contains(fontInfo.name):
            font_index = self.__font_name_to_item_index[fontInfo.name]
            self.__items[font_index].merge(fontInfo)
        elif stringutil.has_chars(fontInfo.name):
            self.__items.append(fontInfo.clone())
            font_index = len(self.__items) - 1
            self.__font_name_to_item_index[fontInfo.name] = font_index

        # AS Only font Name is needed during reading of DOC.
        # It's better to remove CodeToName method and mExternalCodeToFontName to DocFontCodeResolver
        # or combine it with RtfFontCodeResolver.
        # mExternalCodeToFontName can contain several records with the same font name.
        self.__external_code_to_font_name.append(fontInfo.name)

        for font_alt_name in fontInfo.get_alt_name_list():
            if not self.__font_alt_name_to_item_index.contains_key(font_alt_name):
                self.__font_alt_name_to_item_index[font_alt_name] = font_index

        return font_index

    def name_to_code(self, name: str) -> int:
        font_code = self.__font_name_to_item_index[name]

        if StringToIntDictionary.is_null_substitute(font_code):
            return self.merge(FontInfo(name))

        return font_code

    def remove_embedded_fonts(self) -> None:
        for font_info in self:
            font_info.remove_embedded_fonts()

    def remove_unused_fonts(self, validFontIndexes: SortedList[int, int]) -> None:
        items_original = self.__items
        self.clear()

        for font_index in validFontIndexes.keys:
            self.merge(items_original[font_index])

    @property
    def save_subset_fonts(self) -> bool:
        return self.__save_subset_fonts

    @save_subset_fonts.setter
    def save_subset_fonts(self, value: bool) -> None:
        self.__save_subset_fonts = value

    @overload
    def update_embed_font_options(self, docPr: DocPr, /) -> None: ...
    @overload
    def update_embed_font_options(self, fontInfos: FontInfoCollection, /) -> None: ...
    def update_embed_font_options(self, docPr: DocPr | FontInfoCollection, /) -> None:
        if isinstance(docPr, FontInfoCollection):
            self.__embed_true_type_fonts = docPr.embed_true_type_fonts
            self.__embed_system_fonts = docPr.embed_system_fonts
            self.__save_subset_fonts = docPr.save_subset_fonts
        else:
            self.__embed_true_type_fonts = docPr.EmbedTrueTypeFonts
            self.__embed_system_fonts = docPr.EmbedSystemFonts
            self.__save_subset_fonts = docPr.SaveSubsetFonts

    def update_to_used_fonts(self, usedFontNames: ISetGeneric[str]) -> None:
        new_font_names: list[str] = []
        valid_font_indexes = SortedList()

        self.find_new_and_used_existing_fonts(usedFontNames, new_font_names, valid_font_indexes)

        self.remove_unused_fonts(valid_font_indexes)
        self.add_new_fonts(new_font_names)

    def __getitem__(self, name: str | int) -> FontInfo:
        if isinstance(name, int):
            if not 0 <= name < len(self.__items):
                raise ArgumentOutOfRangeException()
            return self.__items[name]

        font_index = self.__font_name_to_item_index[name]
        return None if StringToIntDictionary.is_null_substitute(font_index) else self[font_index]


FontInfoCollection.get_by_name = _api.indexer(None)
