from __future__ import annotations

from typing import overload

from aspose.foundation.base import debug
from aspose.words_foss.model.lists.list import List
from aspose.words_foss.model.lists.listcollection_partial_part_1 import ListCollection_partial_part_1
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttointdictionary import IntToIntDictionary
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.document.revisionsview import RevisionsView
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    IntToIntDictionary = _lazy_import(globals(), 'IntToIntDictionary', 'aspose.foundation.collections.auto.inttointdictionary', 'IntToIntDictionary')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ListDef = _lazy_import(globals(), 'ListDef', 'aspose.words_foss.model.lists.listdef', 'ListDef')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    RevisionsView = _lazy_import(globals(), 'RevisionsView', 'aspose.words_foss.model.document.revisionsview', 'RevisionsView')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')


class ListCollection(ListCollection_partial_part_1):
    def __init__(self, document: DocumentBase) -> None:
        self.__lists: list[List] = []
        self.__list_defs: list[ListDef] = []
        self.__picture_bullets: list[Shape] = []
        self.__list_id_translation_table: IntToIntDictionary = IntToIntDictionary()
        self.__max_used_list_id: int = 0
        self.__max_used_list_def_id: int = 0
        self.__num_id_mac_at_cleanup: object = None
        self.__document: DocumentBase = document

    def add_empty(self, listType: ListType) -> List:
        list_def = self.add_empty_list_def(listType, self.get_next_available_list_def_id())

        return self.add_list(list_def)

    def add_empty_list_def(self, listType: ListType, listDefId: int) -> ListDef:
        # Template code seems to be just random. I think it is enough to make it same as listDefId.
        template_code = listDefId
        list_def = ListDef(self.__document, listDefId, listType, template_code)
        self.add_list_def(list_def)
        return list_def

    @overload
    def add_list(self, listDef: ListDef, /) -> List: ...
    @overload
    def add_list(self, list: List, /) -> None: ...
    def add_list(self, listDef: ListDef | List, /) -> List | None:
        if isinstance(listDef, ListDef):
            list_ = List(self.__document, self.get_next_available_list_id())
            list_.list_def_id = listDef.list_def_id
            self.add_list(list_)
            return list_

        list_ = listDef

        if not self.__list_id_translation_table.contains_key(list_.list_id):
            self.__lists.append(list_)
            self.__list_id_translation_table.add(list_.list_id, len(self.__lists))
        else:
            # WARN. Non-unique ListId.
            pass
        return None

    def add_list_def(self, listDef: ListDef) -> None:
        self.__list_defs.append(listDef)

    @staticmethod
    def clear_first_list_tab_stop(paraPr: ParaPr) -> None:
        if not paraPr.contains(paraattr.TabStops):
            return

        clear_tab_stops = TabStopCollection()
        for i in range(paraPr.tab_stops.count):
            if paraPr.tab_stops[i].alignment == TabAlignment.Clear:
                clear_tab_stops.add(paraPr.tab_stops[i].clone())

        for i in range(paraPr.tab_stops.count):
            if paraPr.tab_stops[i].alignment == TabAlignment.List:
                # andrnosk: WORDSNET-8769 We have to prevent clearing the same TabStop more then one time.
                if clear_tab_stops.get_by_position_twips(paraPr.tab_stops[i].position_twips) is not None:
                    continue

                paraPr.tab_stops.add(
                    TabStop(paraPr.tab_stops[i].position, TabAlignment.Clear, TabLeader.None_)
                )
                break

    def clear_list_style_references_levels(self) -> None:
        for list_def in self.__list_defs:
            if list_def.is_list_style_reference:
                list_def.levels.clear()

    @property
    def count(self) -> int:
        return len(self.__lists)

    @property
    def document(self) -> DocumentBase:
        return self.__document

    def ensure_list_by_list_def(self, listDef: ListDef) -> List:
        existing = self.get_list_by_list_def(listDef)
        if existing is not None:
            return existing
        return self.add_list(listDef)

    def expand_direct_list(self, srcParaPr: ParaPr, dstParaPr: ParaPr) -> None:
        # Expand list formatting of the list applied to the paragraph directly.
        list_level = self.get_direct_list_level(srcParaPr)
        if list_level is not None:
            self.clear_first_list_tab_stop(dstParaPr)
            list_level.para_pr.expand_to(dstParaPr)

            list_ = self.fetch_list_by_list_id(srcParaPr.list_id)
            over = list_.get_formatting_override(srcParaPr.list_level)
            if over is not None:
                over.list_level.para_pr.expand_to(dstParaPr)
        else:
            # WORDSNET-1545, 625 - Microsoft Word seems to be using zero indent for a paragraph that
            # is not bulleted, but formatted with a style that has bullets. We hack to mimic the same.
            if srcParaPr.is_explicitly_not_list_item:
                dstParaPr.first_line_indent = 0
                dstParaPr.left_indent = 0

                # Clear List tab stops.
                if dstParaPr.contains(paraattr.TabStops):
                    for i in range(dstParaPr.tab_stops.count):
                        tab_stop = dstParaPr.tab_stops[i]
                        if tab_stop.alignment == TabAlignment.List:
                            tab_stop.alignment = TabAlignment.Clear
                    dstParaPr.tab_stops.remove_clearing_with_tolerance()

    def fetch_list_by_list_id(self, listId: int) -> List:
        # If there are no lists and the user requests one, we have to create one.
        if self.count == 0:
            self.add_empty(ListType.HybridMultiLevel)

        translated_list_id = self.__list_id_translation_table[listId]

        list_index = (
            (listId - 1)
            if IntToIntDictionary.is_null_substitute(translated_list_id)
            else (translated_list_id - 1)
        )

        # If the list index is out of the valid range, bring it back into the range.
        # This could make the paragraph to refer to a different list, but its acceptable.
        if list_index < 0:
            list_index = 0
        elif list_index >= self.count:
            list_index = self.count - 1

        return self[list_index]

    def fetch_list_by_list_id_resolve_style_reference(self, listId: int) -> List:
        list_ = self.fetch_list_by_list_id(listId)
        if list_.is_list_style_reference:
            # The list is a list style reference, return the list style definition.
            return list_.style.list
        else:
            # Most likely, the list is not a list style reference, therefore return it.
            return list_

    def fix_up_lists_with_circular_references(self) -> None:
        circular_styles: list[Style] = []
        list_defs_to_fix: list[ListDef] = []
        for list_def in self.__list_defs:
            if list_def.style in circular_styles:
                self.remove_list_def_from_circular_reference(list_def, circular_styles)
            else:
                list_defs_to_fix.clear()
                list_defs_to_fix = self.get_list_defs_with_circular_references(list_defs_to_fix, list_def)

                for list_def_to_fix in list_defs_to_fix:
                    self.remove_list_def_from_circular_reference(list_def_to_fix, circular_styles)

    @overload
    def get_direct_list_level(self, paraPr: ParaPr, /) -> ListLevel: ...
    @overload
    def get_direct_list_level(self, paraPr: ParaPr, revisionsView: RevisionsView, /) -> ListLevel: ...
    def get_direct_list_level(self, paraPr: ParaPr, revisionsView: RevisionsView = ..., /) -> ListLevel:
        if revisionsView is ...:
            revisionsView = RevisionsView.Original

        list_id = paraPr.get_direct_attr(paraattr.ListId, revisionsView)
        if list_id is None:
            return None

        if int(list_id) == 0:
            return None

        list_ = self.fetch_list_by_list_id_resolve_style_reference(int(list_id))

        list_level = paraPr.get_direct_attr(paraattr.ListLevel, revisionsView)
        return list_.get_list_level_override_aware(int(list_level) if list_level is not None else 0)

    def get_list_by_list_def(self, listDef: ListDef) -> List:
        for list_ in self.__lists:
            # A comparison by ListDefId will not cache unnecessary ListDef instances.
            if list_.list_def_id == listDef.list_def_id:
                return list_

        return None

    def get_list_by_list_id(self, listId: int) -> List:
        translated_list_id = self.__list_id_translation_table[listId]

        if IntToIntDictionary.is_null_substitute(translated_list_id):
            return None

        list_index = translated_list_id - 1

        # To the user, this function is to return null if the list with this list id is not found.
        # It does not matter that at the moment list id is actually an index, it might change later.
        if (list_index < 0) or (list_index >= self.count):
            return None
        else:
            return self[list_index]

    @staticmethod
    def get_list_defs_with_circular_references(listDefs: list[ListDef], listDef: ListDef) -> list[ListDef]:
        if (listDef is None) or (listDef.style is None) or listDef.is_list_style_definition:
            listDefs.clear()
            return listDefs

        if listDef in listDefs:
            # The C# loop removes the items before listDef while it enumerates listDefs, which .NET
            # rejects unless listDef comes first; here the loop runs over a copy of the list.
            for item in list(listDefs):
                if item is listDef:
                    break
                listDefs.remove(item)
            return listDefs

        listDefs.append(listDef)

        return ListCollection.get_list_defs_with_circular_references(listDefs, listDef.style.list.list_def)

    def get_next_available_list_def_id(self) -> int:
        if self.__max_used_list_def_id == 0:
            for list_def in self.__list_defs:
                self.__max_used_list_def_id = max(self.__max_used_list_def_id, list_def.list_def_id)
        self.__max_used_list_def_id += 1
        return self.__max_used_list_def_id

    def get_next_available_list_id(self) -> int:
        # andrnosk: WORDSNET-8699 To get correct next available ListId,
        # we have to find out current maximum ListId and increase it.
        if self.__max_used_list_id == 0:
            for list_ in self.__lists:
                self.__max_used_list_id = max(self.__max_used_list_id, list_.list_id)
        self.__max_used_list_id += 1
        return self.__max_used_list_id

    def get_picture_bullet(self, index: int) -> Shape:
        if not (0 <= index < len(self.__picture_bullets)):
            raise ArgumentOutOfRangeException("index")
        return self.__picture_bullets[index]

    def get_translated_list_id(self, listId: int) -> int:
        new_list_id = self.__list_id_translation_table[listId]

        return listId if IntToIntDictionary.is_null_substitute(new_list_id) else new_list_id

    @property
    def list_defs(self) -> list[ListDef]:
        return self.__list_defs

    @property
    def list_id_translation_table(self) -> IntToIntDictionary:
        return self.__list_id_translation_table

    @property
    def num_id_mac_at_cleanup(self) -> object:
        return self.__num_id_mac_at_cleanup

    @num_id_mac_at_cleanup.setter
    def num_id_mac_at_cleanup(self, value: object) -> None:
        self.__num_id_mac_at_cleanup = value

    def remove_core(self, listId: int) -> None:
        new_translation_table = IntToIntDictionary(self.__list_id_translation_table.count - 1)

        removed_list_index = self.__list_id_translation_table[listId]
        if IntToIntDictionary.is_null_substitute(removed_list_index):
            raise ArgumentOutOfRangeException("listId")

        self.__list_id_translation_table.remove(listId)

        # Update translation table.
        enumerator = self.__list_id_translation_table.get_enumerator()
        while enumerator.move_next():
            key = enumerator.current_key
            value = enumerator.current_value

            if value < removed_list_index:
                new_translation_table.add(key, value)
            elif value > removed_list_index:
                new_translation_table.add(key, value - 1)

        index = removed_list_index - 1
        if not (0 <= index < len(self.__lists)):
            raise ArgumentOutOfRangeException("index")
        del self.__lists[index]
        self.__list_id_translation_table = new_translation_table

    @staticmethod
    def remove_list_def_from_circular_reference(listDef: ListDef, circularStyles: list[Style]) -> None:
        list_style = listDef.style
        if list_style not in circularStyles:
            circularStyles.append(list_style)
        list_style.para_pr.remove(paraattr.ListId)
        listDef.list_style_istd = styleindex.NoList
        listDef.purge_levels()

    def remove_translation(self) -> None:
        for i in range(self.count):
            self[i].set_list_id(i + 1)

        # Make 1to1 translation table so lists will be sorted by ListId.
        self.__list_id_translation_table.clear()
        for i in range(self.count):
            self.__list_id_translation_table.add(i + 1, i + 1)

    def set_max_list_def_id(self, value: int) -> None:
        self.__max_used_list_def_id = value

    def __getitem__(self, index: int | str) -> List:
        if isinstance(index, str):
            list_def_name = index
            if not stringutil.has_chars(list_def_name):
                return None

            # An enumeration through mListDefs will not create unnecessary ListDef instances.
            for list_def in self.__list_defs:
                if stringutil.equals_ignore_case(list_def.name, list_def_name):
                    return self.ensure_list_by_list_def(list_def)

            return None

        if not (0 <= index < len(self.__lists)):
            raise ArgumentOutOfRangeException("index")
        return self.__lists[index]


from inspect import getattr_static as _static

ListCollection.get_list_by_list_id = _api.keywords(_static(ListCollection, 'get_list_by_list_id'), False, [['listId']])
