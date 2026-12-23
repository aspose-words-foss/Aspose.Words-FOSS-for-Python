from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists import listlevel
    from aspose.words_foss.model.lists import listtype
    from aspose.words_foss.model.settings import mswordversioncore
    from aspose.words_foss.model.document import ooxmlcomplianceinfo
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listleveloverridecollection import ListLevelOverrideCollection
else:
    listlevel = _lazy_import(globals(), 'listlevel', 'aspose.words_foss.model.lists', 'listlevel')
    listtype = _lazy_import(globals(), 'listtype', 'aspose.words_foss.model.lists', 'listtype')
    mswordversioncore = _lazy_import(globals(), 'mswordversioncore', 'aspose.words_foss.model.settings', 'mswordversioncore')
    ooxmlcomplianceinfo = _lazy_import(globals(), 'ooxmlcomplianceinfo', 'aspose.words_foss.model.document', 'ooxmlcomplianceinfo')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ListDef = _lazy_import(globals(), 'ListDef', 'aspose.words_foss.model.lists.listdef', 'ListDef')
    ListLevelOverrideCollection = _lazy_import(globals(), 'ListLevelOverrideCollection', 'aspose.words_foss.model.lists.listleveloverridecollection', 'ListLevelOverrideCollection')

if TYPE_CHECKING:
    from aspose.foundation.base.pair import Pair
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listlevelcollection import ListLevelCollection
    from aspose.words_foss.model.lists.listleveloverride import ListLevelOverride
    from aspose.words_foss.model.styles.style import Style


class List:
    @overload
    def __init__(self, document: DocumentBase, listId: int, /) -> None: ...
    @overload
    def __init__(self, listDef: ListDef, listId: int, /) -> None: ...
    def __init__(self, document: DocumentBase | ListDef, listId: int, /) -> None:
        self.__durable_id: int = 0
        self.__overrides: ListLevelOverrideCollection = ListLevelOverrideCollection()
        self.__list_def_cache: ListDef | None = None
        self.__list_def_id: int = 0
        self.__list_id: int = listId
        self.__document: DocumentBase | None = None
        if isinstance(document, ListDef):
            self.__list_def_cache = document
            self.__document = document.document
            self.__list_def_id = document.list_def_id
        else:
            self.__document = document

    @staticmethod
    def are_same_legacy_lists(expected: List, actual: List) -> bool:
        equal_style = True
        if expected.list_levels.count != actual.list_levels.count:
            return False
        for i in range(expected.list_levels.count):
            if not listlevel.ListLevel.are_same_legacy_list_levels(
                expected.list_levels[i], actual.list_levels[i]
            ):
                equal_style = False
                break
        return equal_style

    def clear_list_def_cache(self) -> None:
        self.__list_def_cache = None

    def clone(self, document: DocumentBase, listId: int) -> List:
        lhs: List = copy.copy(self)
        lhs.__document = document
        lhs.__list_id = listId
        lhs.__list_def_cache = None
        lhs.__overrides = ListLevelOverrideCollection()
        for item in self.__overrides:
            lhs.__overrides.add(item.clone(document))
        return lhs

    @overload
    def compare_to(self, obj: object, /) -> int: ...
    @overload
    def compare_to(self, other: List, /) -> int: ...
    def compare_to(self, obj: object | List, /) -> int:
        other = obj  # the C# casts obj to List
        if self.list_id < other.list_id:
            return -1
        if self.list_id > other.list_id:
            return 1
        return 0

    @property
    def document(self) -> DocumentBase:
        return self.__document

    @property
    def durable_id(self) -> int:
        return self.__durable_id

    @durable_id.setter
    def durable_id(self, value: int) -> None:
        self.__durable_id = value

    @overload
    def equals(self, list: List, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, list: List | object, /) -> bool:
        if list is None:
            return False
        if self is list:
            return True
        if type(list) is not List:
            return False
        return self.equals_core(list, HashSetGeneric())

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def equals_core(self, list: List, alreadyComparedLinkedStyles: HashSetGeneric[Pair]) -> bool:
        if list is None:
            return False
        if not self.list_def.equals_core(list.list_def, alreadyComparedLinkedStyles):
            return False
        if not self.overrides.equals_core(list.overrides, alreadyComparedLinkedStyles):
            return False
        return True

    def get_formatting_override(self, level: int) -> ListLevelOverride:
        # WORDSNET-17717 When ListDef.ListType is singleLevel, get 0-th levelOverride.ListLevel, regardless the requested level.
        override_lvl_number = level if self.is_multi_level else 0
        for level_override in self.__overrides:
            if level_override.list_level.level_number == override_lvl_number and level_override.IsFormatting:
                return level_override
        return None

    def get_hash_code(self) -> int:
        hash_code = self.list_def.get_hash_code()
        hash_code = (hash_code * 397) ^ self.__overrides.get_hash_code()
        return hash_code

    def get_list_level_override_aware(self, level: int) -> ListLevel:
        over = self.get_formatting_override(level)
        if over is not None:
            return over.list_level
        return self.list_levels.fetch_list_level(level)

    def get_override(self, level: int) -> ListLevelOverride:
        for level_override in self.__overrides:
            if level_override.list_level.level_number == level:
                return level_override
        return None

    def get_start_at_override(self, level: int) -> ListLevelOverride:
        for level_override in self.__overrides:
            if level_override.list_level.level_number == level and level_override.IsStartAt:
                return level_override
        return None

    def get_start_at_override_aware(self, level: int) -> int:
        over = self.get_start_at_override(level)
        if over is not None:
            return over.start_at_real

        # WORDSNET-15226, 17658. We must rely on TerminalListDef Levels in a common situation.
        # But in the case, when StyleReference ListDef has its own ListLevels, we must rely on
        # the own ListLevels.
        list_levels = self.list_def.get_list_levels()

        # WORDSNET-21255 Rely on TerminalListDef levels when we have no list levels.
        if list_levels.count == 0:
            list_levels = self.list_def.get_terminal_list_def().levels

        return list_levels.fetch_list_level(level).start_at

    def has_same_template(self, other: List) -> bool:
        return self.list_def_id == other.list_def_id

    @property
    def is_list_style_definition(self) -> bool:
        return self.list_def.is_list_style_definition

    @property
    def is_list_style_reference(self) -> bool:
        return self.list_def.is_list_style_reference

    @property
    def is_multi_level(self) -> bool:
        return self.list_def.list_type != listtype.ListType.SingleLevel

    @property
    def is_restart_at_each_section(self) -> bool:
        return self.list_def.is_restart_at_each_section

    @is_restart_at_each_section.setter
    def is_restart_at_each_section(self, value: bool) -> None:
        self.list_def.is_restart_at_each_section = value
        if value:
            ooxmlcomplianceinfo.OoxmlComplianceInfo.mark_as_has_docx_extensions_of(
                self.document.fetch_document(),
                mswordversioncore.MsWordVersionCore.Word2013,
            )

    def is_start_at_overridden(self, level: int) -> bool:
        return self.get_start_at_override(level) is not None

    @property
    def list_def(self) -> ListDef:
        if self.__list_def_cache is None:
            self.__list_def_cache = self.__document.lists.fetch_list_def_by_list_def_id(self.__list_def_id)
        return self.__list_def_cache

    @property
    def list_def_id(self) -> int:
        return self.__list_def_id

    @list_def_id.setter
    def list_def_id(self, value: int) -> None:
        self.__list_def_id = value

    @property
    def list_id(self) -> int:
        return self.__list_id

    @property
    def list_levels(self) -> ListLevelCollection:
        return self.list_def.get_terminal_list_def().levels

    @property
    def overrides(self) -> ListLevelOverrideCollection:
        return self.__overrides

    def set_list_id(self, listId: int) -> None:
        self.__list_id = listId

    @property
    def style(self) -> Style:
        # In the model, ListDef does not refer to the Nil style, it can refer to the NoList style.
        # But for the public interface it is better if we return null in this case.
        if self.list_def.list_style_istd != styleindex.NoList:
            return self.list_def.style
        return None


from inspect import getattr_static as _static

List.__init__ = _api.keywords(_static(List, '__init__'), False, [['document', 'listId'], ['listDef', 'listId']])
List.compare_to = _api.keywords(_static(List, 'compare_to'), False, [['obj'], ['other']])
List.equals = _api.keywords(_static(List, 'equals'), False, [['list'], ['obj']])
