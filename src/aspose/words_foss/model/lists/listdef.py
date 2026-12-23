from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base.pair import Pair
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.revisions.editsession import EditSession
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listlevelcollection import ListLevelCollection
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.styles.style import Style
else:
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')
    ListLevelCollection = _lazy_import(globals(), 'ListLevelCollection', 'aspose.words_foss.model.lists.listlevelcollection', 'ListLevelCollection')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')


class ListDef:
    @overload
    def __init__(self, document: DocumentBase, /) -> None: ...
    @overload
    def __init__(self, document: DocumentBase, listDefId: int, listType: ListType, templateCode: int, /) -> None: ...
    def __init__(self, document: DocumentBase, listDefId: int = ..., listType: ListType = ..., templateCode: int = ..., /) -> None:
        self.__document: DocumentBase = document
        self.__list_def_id: int = 0
        self.__list_type: ListType = ListType.MultiLevel
        self.__template_code: int = 0
        self.__name: str = None
        self.__list_style_istd: int = styleindex.NoList
        self.__is_restart_at_each_section: bool = False
        if listDefId is ...:
            self.__levels: ListLevelCollection = ListLevelCollection()
        else:
            self.__list_def_id = listDefId
            self.__list_type = listType
            self.__template_code = templateCode
            self.__levels = ListLevelCollection(document, listType)

    def clone(self, document: DocumentBase, listDefId: int) -> ListDef:
        lhs: ListDef = copy.copy(self)
        lhs.__document = document
        lhs.__list_def_id = listDefId
        lhs.__levels = self.__levels.clone(document)
        return lhs

    @overload
    def compare_to(self, obj: object, /) -> int: ...
    @overload
    def compare_to(self, other: ListDef, /) -> int: ...
    def compare_to(self, obj: object | ListDef, /) -> int:
        other: int = obj.list_def_id
        return (self.__list_def_id > other) - (self.__list_def_id < other)

    def create_number_revision(self, listLevel: int, session: EditSession) -> 'ParagraphNumberRevision':
        from aspose.words_foss.model.revisions.paragraphnumberrevision import ParagraphNumberRevision


        if listLevel >= self.levels.count:
            return None

        revision = ParagraphNumberRevision()
        revision.author = session.author
        revision.date_time = session.date_time

        revision.was_numbered = True
        revision.number_format = self.__levels[listLevel].number_format

        for i in range(listLevel + 1):
            level = self.__levels[i]
            revision.number_styles[i] = level.number_style
            revision.number_values[i] = level.start_at

        return revision

    @property
    def document(self) -> DocumentBase:
        return self.__document

    def equals(self, listDef: ListDef) -> bool:
        return self.equals_core(listDef, HashSetGeneric())

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def equals_core(self, listDef: ListDef, alreadyComparedLinkedStyles: HashSetGeneric[Pair]) -> bool:
        if not isinstance(listDef, ListDef):
            return False

        if self.list_type != listDef.list_type:
            return False

        if self.levels.count != listDef.levels.count:
            return False

        if self.is_list_style_definition != listDef.is_list_style_definition:
            return False

        if self.is_list_style_reference != listDef.is_list_style_reference:
            return False

        style = self.style
        if (style is not None) and (not style.equals(listDef.style, alreadyComparedLinkedStyles)):
            return False

        for i in range(self.levels.count):
            if not self.levels[i].equals_core(listDef.levels[i], alreadyComparedLinkedStyles):
                return False

        return True

    def get_hash_code(self) -> int:
        hash_code = int(self.list_type)
        hash_code = ((hash_code * 397) ^ int(self.is_list_style_definition)) & 0xFFFFFFFF
        hash_code = ((hash_code * 397) ^ int(self.is_list_style_reference)) & 0xFFFFFFFF

        for i in range(self.levels.count):
            hash_code = ((hash_code * 397) ^ self.levels[i].get_hash_code()) & 0xFFFFFFFF

        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_list_levels(self) -> ListLevelCollection:
        if self.is_list_style_reference and (self.levels.count == 0):
            return self.get_terminal_list_def().levels
        return self.levels

    def get_terminal_list_def(self) -> ListDef:
        # WORDSNET-17658 Restored recursion.
        if self.is_list_style_reference:
            return self.style.list.list_def.get_terminal_list_def()

        # WORDSNET-20030 Return NoList when ListLevels is empty.
        if self.levels.count > 0:
            return self
        return self.__document.styles.get_by_istd(styleindex.NoList, False).list.list_def

    @property
    def is_list_style_definition(self) -> bool:
        # This object is a list style definition when the list style references this list definition.
        style = self.style
        return (style is not None) and (style.list.list_def is self)

    @property
    def is_list_style_reference(self) -> bool:
        # This object is a list style reference when the list style references another list definition.
        style = self.style
        return (style is not None) and (style.list.list_def is not self)

    @property
    def is_restart_at_each_section(self) -> bool:
        return self.__is_restart_at_each_section

    @is_restart_at_each_section.setter
    def is_restart_at_each_section(self, value: bool) -> None:
        self.__is_restart_at_each_section = value

    @property
    def levels(self) -> ListLevelCollection:
        return self.__levels

    @property
    def list_def_id(self) -> int:
        return self.__list_def_id

    @property
    def list_style_istd(self) -> int:
        return self.__list_style_istd

    @list_style_istd.setter
    def list_style_istd(self, value: int) -> None:
        self.__list_style_istd = value

        # WORDSNET-1098 Version 3.7 creates documents that crash Word2002.
        # We should never write StyleIndex.Nil as this crashes MS Word 2002.
        if self.__list_style_istd == styleindex.Nil:
            self.__list_style_istd = styleindex.NoList

    @property
    def list_type(self) -> ListType:
        return self.__list_type

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value

    def purge_levels(self) -> None:
        self.__levels = ListLevelCollection(self.__document, self.__list_type)

    def set_list_def_id(self, listDefId: int) -> None:
        self.__list_def_id = listDefId

    def set_list_type(self, listType: ListType) -> None:
        self.__list_type = listType

    def set_template_code(self, templateCode: int) -> None:
        self.__template_code = templateCode

    @property
    def style(self) -> Style:
        if (self.__list_style_istd == styleindex.Nil) or (self.__list_style_istd == styleindex.NoList):
            return None

        style = self.__document.styles.get_by_istd(self.__list_style_istd, True)
        if (style is not None) and (style.type_ == StyleType.List):
            return style
        return None

    @property
    def template_code(self) -> int:
        return self.__template_code