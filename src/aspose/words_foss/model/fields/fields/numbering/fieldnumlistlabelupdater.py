from __future__ import annotations
from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater_partial_part_1 import FieldNumListLabelUpdater_partial_part_1
from aspose.words_foss.model.fields.fields.numbering.fieldnumlistlabelupdater_partial_part_2 import FieldNumListLabelUpdater_partial_part_2

from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.text.outlinelevel import OutlineLevel
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import languageonly
    from aspose.foundation.collections import dictionaryextension
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.foundation.common import systempal
    from dotnet.exceptions import IndexOutOfRangeException
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype import FieldNumListType
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listnumbergenerator import ListNumberGenerator
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    languageonly = _lazy_import(globals(), 'languageonly', 'aspose.foundation.base', 'languageonly')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    IndexOutOfRangeException = _lazy_import(globals(), 'IndexOutOfRangeException', 'dotnet.exceptions', 'IndexOutOfRangeException')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')


class FieldNumListLabelUpdater(FieldNumListLabelUpdater_partial_part_1, FieldNumListLabelUpdater_partial_part_2):
    __list_num_number_list_def_name_index: int = 0
    __list_num_outline_list_def_name_index: int = 1
    __list_num_legal_list_def_name_index: int = 2
    __invalid_list_level: int = -1
    __default_field_num_list_def_names: list[str] = ["NumberDefault", "OutlineDefault", "LegalDefault"]
    __field_num_list_def_names: dict[int, list[str]] = {
    12: ['NuméroDéfaut', 'PlanDéfaut', 'LégalDéfaut'],
    7: ['NummerStandard', 'GliederungStandard', 'DezimalStandard'],
    16: ['NumeroPredef', 'StrutturaPredef', 'LegalePredef'],
    10: ['NúmeroPredeterminado', 'EsquemaPredeterminado', 'OficioPredeterminado'],
    22: ['Número Predefinido', 'Destaque Predefinido', 'Legal Predefinido'],
}
    __list_level_objects: list[object]

    class AutoNumListKey:
        def __init__(self, listType: FieldNumListType, separator: str, hasTrailingSeparator: bool, style: NumberStyle) -> None:
            self.__list_type: FieldNumListType = listType
            self.__separator: str = separator
            self.__has_trailing_separator: bool = hasTrailingSeparator
            self.__style: NumberStyle = style

        @overload
        def equals(self, other: FieldNumListLabelUpdater.AutoNumListKey, /) -> bool: ...
        @overload
        def equals(self, obj: object, /) -> bool: ...
        def equals(self, other: FieldNumListLabelUpdater.AutoNumListKey | object, /) -> bool:
            if not isinstance(other, FieldNumListLabelUpdater.AutoNumListKey):
                return False
            if other is self:
                return True
            return (other.__list_type == self.__list_type
                    and other.__separator == self.__separator
                    and other.__has_trailing_separator == self.__has_trailing_separator
                    and other.__style == self.__style)

        def __eq__(self, other: object) -> bool:
            return self.equals(other)

        def get_hash_code(self) -> int:
            # Char's size is 2 bytes.
            return ord(self.__separator) | (int(self.__has_trailing_separator) << 16) | (int(self.__list_type) << 17)

        def __hash__(self) -> int:
            return self.get_hash_code()

    class ListNumContext:
        def __init__(self) -> None:
            self.__base_list: List = None
            self.__last_heading_list_level: int = FieldNumListLabelUpdater._FieldNumListLabelUpdater__invalid_list_level

        @property
        def base_list(self) -> List:
            return self.__base_list

        @base_list.setter
        def base_list(self, value: List) -> None:
            self.__base_list = value

        @property
        def last_heading_list_level(self) -> int:
            return self.__last_heading_list_level

        @last_heading_list_level.setter
        def last_heading_list_level(self, value: int) -> None:
            self.__last_heading_list_level = value

    def __init__(self, document: Document) -> None:
        self.__document: Document = document
        self.__field_num_list_def: ListDef = None
        self.__field_lock_count: int = 0
        self.__current_list_number_generator: ListNumberGenerator = None
        self.__current_list_num_context: FieldNumListLabelUpdater.ListNumContext = None
        self.__paragraph_heading_list_level: int = FieldNumListLabelUpdater.__invalid_list_level
        self.__paragraph_is_inside_body: bool = False
        self.__paragraph_has_auto_num_field: bool = False
        self.__paragraph_has_list_num_break: bool = False
        self.__paragraph_last_list_num_field_end: Node = None
        self.__paragraph_list_num_base_list: List = None
        self.__paragraph_list_num_list_levels: SortedIntegerListGeneric[object] = SortedIntegerListGeneric()
        self.__list_num_named_lists: StringToObjDictionary[List] = None
        self.__list_num_contexts: dict[ListNumberGenerator, FieldNumListLabelUpdater.ListNumContext] = {}
        self.__auto_num_lists: dict[FieldNumListLabelUpdater.AutoNumListKey, List] = None
        self.__auto_num_list_numbers: list[int] = None
        self.__last_auto_num_heading_list_level: int = FieldNumListLabelUpdater.__invalid_list_level
        document.clear_field_num_list_labels()

    @staticmethod
    def build_list_level_objects() -> list[object]:
        # Using of this array reduces frequent boxing/unboxing operations.
        list_level_objects: list[object] = [object() for _ in range(ListLevel.MaxLevels)]
        return list_level_objects

    @classmethod
    def _static_init(cls) -> None:
        cls.__list_level_objects = cls.build_list_level_objects()

    def clear_paragraph_list_num_list_levels(self) -> None:
        # SortedIntegerList.Clear() reallocates resources regardless of whether the underlying list
        # contains any elements or not. Let's handle this properly as the list is empty almost all the time.
        if self.__paragraph_list_num_list_levels.count != 0:
            self.__paragraph_list_num_list_levels.clear()

    @staticmethod
    def current_language_field_num_list_def_names() -> list[str]:
        language = languageonly.to_language_only(systempal.get_current_culture().LCID)
        return dictionaryextension.get_value_or_default(
            FieldNumListLabelUpdater.__field_num_list_def_names,
            language,
            FieldNumListLabelUpdater.__default_field_num_list_def_names)

    def decrement_field_lock_count(self, fieldType: FieldType) -> None:
        if FieldNumListLabelUpdater.is_nested_num_field_ignored(fieldType) and self.__field_lock_count > 0:
            self.__field_lock_count -= 1

    @staticmethod
    def extract_paragraph_heading_list_level(paragraph: Paragraph) -> int:
        heading_style = FieldNumListLabelUpdater.get_heading_style(paragraph.get_paragraph_style(RevisionsView.Final))
        if heading_style is not None:
            return heading_style.istd - styleindex.Heading1

        # WORDSNET-16900 Use paragraph outline level when it does not have a heading style applied
        outline_level = OutlineLevel(paragraph.fetch_para_attr(paraattr.OutlineLevel, RevisionsView.Final))
        if outline_level != OutlineLevel.BodyText:
            return int(outline_level)

        return FieldNumListLabelUpdater.__invalid_list_level

    @staticmethod
    def get_heading_style(style: Style) -> Style:
        if style.is_heading:
            return style

        base_style = style.get_base_style()
        if base_style is None:
            return None

        return FieldNumListLabelUpdater.get_heading_style(base_style)

    def get_paragraph_list_num_list_level(self, list: List) -> int:
        level_object = self.__paragraph_list_num_list_levels[list.list_def_id]
        if level_object is None:
            return FieldNumListLabelUpdater.__invalid_list_level

        for index, candidate in enumerate(FieldNumListLabelUpdater.__list_level_objects):
            if candidate is level_object:
                return index
        return -1

    @staticmethod
    def is_nested_num_field_ignored(fieldType: FieldType) -> bool:
        if fieldType == FieldType.FieldEquation:
            return False
        return True

    def process_area(self, generator: ListNumberGenerator) -> None:
        self.process_current_list_number_generator(generator)

    def process_current_list_number_generator(self, generator: ListNumberGenerator) -> None:
        # If current list number generator is not changed, simply return.
        if self.__current_list_number_generator is generator:
            return

        # Make a LISTNUM context relative to the current list number generator current.
        # Each number generator is relative to its own numbering area, so each has its own LISTNUM context.
        self.__current_list_num_context = dictionaryextension.get_value_or_null(self.__list_num_contexts, generator)
        if self.__current_list_num_context is None:
            self.__current_list_num_context = FieldNumListLabelUpdater.ListNumContext()
            self.__list_num_contexts[generator] = self.__current_list_num_context

        # Set current list number generator.
        self.__current_list_number_generator = generator

    def process_field_end(self, fieldEnd: FieldEnd) -> None:
        # Do not process deleted fields.
        if fieldEnd.is_delete_revision:
            return

        if not fieldEnd.has_separator:
            self.decrement_field_lock_count(fieldEnd.field_type)

    def process_field_separator(self, fieldSeparator: FieldSeparator) -> None:
        # Do not process deleted fields.
        if fieldSeparator.is_delete_revision:
            return

        self.decrement_field_lock_count(fieldSeparator.field_type)

    def process_paragraph_heading_list_level(self, paragraph: Paragraph) -> None:
        # Remember the heading level of the last paragraph if it has a heading style applied.
        if self.__paragraph_heading_list_level != FieldNumListLabelUpdater.__invalid_list_level:
            self.__current_list_num_context.last_heading_list_level = self.__paragraph_heading_list_level

            # We should consider only paragraphs inside a body which contain a FIELDNUM entry for AUTONUM fields.
            if self.__paragraph_is_inside_body and self.__paragraph_has_auto_num_field:
                self.__last_auto_num_heading_list_level = self.__paragraph_heading_list_level

        # Calculate the zero-based heading level for the new paragraph basing on a style or outline level applied.
        self.__paragraph_heading_list_level = FieldNumListLabelUpdater.extract_paragraph_heading_list_level(paragraph)

    def set_paragraph_list_num_list_level(self, list: List, level: int) -> None:
        list_level_objects = FieldNumListLabelUpdater.__list_level_objects
        level = min(level, len(list_level_objects) - 1)
        key = list.list_def_id
        if not 0 <= level < len(list_level_objects):
            raise IndexOutOfRangeException()
        self.__paragraph_list_num_list_levels[key] = list_level_objects[level]


FieldNumListLabelUpdater._static_init()