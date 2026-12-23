from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.indexandtables import fieldindexandtablesutil
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
else:
    fieldindexandtablesutil = _lazy_import(globals(), 'fieldindexandtablesutil', 'aspose.words_foss.model.fields.fields.indexandtables', 'fieldindexandtablesutil')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.indexandtables.fieldxe import FieldXE


class FieldCodeXE:
    def __init__(self, field: "FieldXE") -> None:
        # WORDSNET-22419 NullReferenceException occurs during UpdateFields.
        self.__text_range = field.text_range
        self.__text = field.text
        self.__is_bold = field.is_bold
        self.__is_italic = field.is_italic
        self.__entry_type = field.entry_type
        self.__entry_type_core = fieldindexandtablesutil.FieldIndexAndTablesUtil.get_index_entry_type(self.__entry_type)
        self.__page_range_bookmark_name = field.page_range_bookmark_name
        self.__page_number_replacement_range = field.page_number_replacement_range
        self.__page_number_replacement = field.page_number_replacement
        self.__yomi = field.yomi

    @property
    def entry_type(self) -> str:
        return self.__entry_type

    @property
    def entry_type_core(self) -> int:
        return self.__entry_type_core

    @property
    def has_page_number_replacement(self) -> bool:
        return self.__page_number_replacement is not None

    @property
    def has_page_range_bookmark_name(self) -> bool:
        return self.__page_range_bookmark_name is not None

    @property
    def is_bold(self) -> bool:
        return self.__is_bold

    @property
    def is_italic(self) -> bool:
        return self.__is_italic

    @property
    def page_number_replacement(self) -> str:
        return self.__page_number_replacement

    @property
    def page_number_replacement_range(self) -> NodeRange:
        return self.__page_number_replacement_range

    @property
    def page_range_bookmark_name(self) -> str:
        return self.__page_range_bookmark_name

    @property
    def text(self) -> str:
        return self.__text

    @property
    def text_range(self) -> NodeRange:
        return self.__text_range

    @property
    def yomi(self) -> str:
        return self.__yomi