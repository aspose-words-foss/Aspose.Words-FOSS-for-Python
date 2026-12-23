from __future__ import annotations
from aspose.words_foss.model.lists.listlabel_partial_part_1 import ListLabel_partial_part_1

from typing import TYPE_CHECKING

from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.document.revisionsview import RevisionsView
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')

if TYPE_CHECKING:
    from aspose.words_foss.model.text.listformat import ListFormat
    from aspose.words_foss.model.lists.listnumberstate import ListNumberState
    from aspose.words_foss.model.text.paragraph import Paragraph


class ListLabel(ListLabel_partial_part_1, IRunAttrSource):
    def __init__(self, para: Paragraph) -> None:
        self.__para: Paragraph = para
        self.__list_format: ListFormat = para.list_format
        self.__font: Font = None
        self.__label_fragments_original: list[str] = None
        self.__label_fragments_final: list[str] = None
        self.__label_arabic_numbers_original: list[str] = None
        self.__label_arabic_numbers_final: list[str] = None
        self.__number_state_original: ListNumberState = None
        self.__number_state_final: ListNumberState = None

    @property
    def font(self) -> Font:
        if self.__font is None:
            self.__font = Font(self, self.__para.document)
        return self.__font

    @property
    def has_chars(self) -> bool:
        return arrayutil.has_data(self.__label_fragments_original)

    @property
    def has_chars_final(self) -> bool:
        return arrayutil.has_data(self.__label_fragments_final)

    @property
    def label_arabic_numbers(self) -> list[str]:
        return self.__label_arabic_numbers_original

    @property
    def label_arabic_numbers_final(self) -> list[str]:
        return self.__label_arabic_numbers_final

    @property
    def label_arabic_numbers_original(self) -> list[str]:
        return self.__label_arabic_numbers_original

    @property
    def label_fragments(self) -> list[str]:
        return self.__label_fragments_original

    @property
    def label_fragments_final(self) -> list[str]:
        return self.__label_fragments_final

    @property
    def label_fragments_original(self) -> list[str]:
        return self.__label_fragments_original

    @property
    def label_string(self) -> str:
        from aspose.words_foss.model.document.document import Document

        doc = self.__para.document
        if isinstance(doc, Document) and doc.revisions_view == RevisionsView.Final:
            return self.label_string_final
        return self.label_string_original

    @property
    def label_string_final(self) -> str:
        return arrayutil.string_array_to_string(self.__label_fragments_final)

    @property
    def label_string_original(self) -> str:
        return arrayutil.string_array_to_string(self.__label_fragments_original)

    @property
    def label_value(self) -> int:
        if self.__number_state_original is None:
            return 0
        return self.__number_state_original.get_number()

    @property
    def label_value_final(self) -> int:
        if self.__number_state_final is None:
            return 0
        return self.__number_state_final.get_number()

    @property
    def number_state(self) -> ListNumberState:
        return self.__number_state_original

    @property
    def number_state_final(self) -> ListNumberState:
        return self.__number_state_final

    def set_label_string_and_value(self, labelFragments: list[str], labelArabicNumbers: list[str], listNumberState: ListNumberState, view: RevisionsView) -> None:
        if view == RevisionsView.Original:
            self.__label_fragments_original = labelFragments
            self.__label_arabic_numbers_original = labelArabicNumbers
            self.__number_state_original = listNumberState
        else:
            self.__label_fragments_final = labelFragments
            self.__label_arabic_numbers_final = labelArabicNumbers
            self.__number_state_final = listNumberState

    @property
    def trailing_character(self) -> ListTrailingCharacter:
        if self.__number_state_original is None:
            return ListTrailingCharacter.Nothing
        return self.__number_state_original.get_list_level().trailing_character

    @property
    def trailing_character_final(self) -> ListTrailingCharacter:
        if self.__number_state_final is None:
            return ListTrailingCharacter.Nothing
        return self.__number_state_final.get_list_level().trailing_character