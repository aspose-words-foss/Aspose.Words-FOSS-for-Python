from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype import FieldNumListType
    from aspose.words_foss.model.lists.listdef import ListDef
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.styles import styleindex
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    FieldNumListType = _lazy_import(globals(), 'FieldNumListType', 'aspose.words_foss.model.fields.fields.numbering.fieldnumlisttype', 'FieldNumListType')
    ListDef = _lazy_import(globals(), 'ListDef', 'aspose.words_foss.model.lists.listdef', 'ListDef')
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')

FieldNumListDefId: int = -1
__list_num_list_id: int = 0
__auto_num_list_id: int = 1


def create_auto_num_list(document: DocumentBase, listDef: ListDef, listType: FieldNumListType, separator: str, hasTrailingSeparator: bool, numberStyle: NumberStyle) -> 'List':
    list_ = create_field_num_list(document, listDef, __auto_num_list_id)
    if listType == FieldNumListType.Number:
        init_auto_num_number_list(list_, separator, numberStyle)
    elif listType == FieldNumListType.Outline:
        # Use ListDef level definitions.
        pass
    elif listType == FieldNumListType.Legal:
        init_auto_num_legal_list(list_, separator, hasTrailingSeparator, numberStyle)
    else:
        raise ArgumentOutOfRangeException("listType")

    return list_


def create_field_num_list(document: DocumentBase, listDef: ListDef, listId: int) -> 'List':
    from aspose.words_foss.model.lists.list import List

    if listDef is not None:
        return List(listDef, listId)

    # Create a ListDef instance if a null reference is passed.
    listDef = ListDef(document, FieldNumListDefId, ListType.MultiLevel, 0)
    list_ = List(listDef, listId)

    # Outline numbering format is the same for all of the LISTNUM and AUTONUM fields,
    # so let's use it to define ListDef levels.
    init_field_num_list_level(list_, 0, NumberStyle.UppercaseRoman, "\x00.", False)
    init_field_num_list_level(list_, 1, NumberStyle.UppercaseLetter, "\x01.", False)
    init_field_num_list_level(list_, 2, NumberStyle.Arabic, "\x02.", False)
    init_field_num_list_level(list_, 3, NumberStyle.LowercaseLetter, "\x03)", False)
    init_field_num_list_level(list_, 4, NumberStyle.Arabic, "(\x04)", False)
    init_field_num_list_level(list_, 5, NumberStyle.LowercaseLetter, "(\x05)", False)
    init_field_num_list_level(list_, 6, NumberStyle.LowercaseRoman, "(\x06)", False)
    init_field_num_list_level(list_, 7, NumberStyle.LowercaseLetter, "(\x07)", False)
    init_field_num_list_level(list_, 8, NumberStyle.LowercaseRoman, "(\x08)", False)

    return list_


def create_list_num_list(document: DocumentBase, listDef: ListDef, listType: FieldNumListType) -> 'List':
    list_ = create_field_num_list(document, listDef, __list_num_list_id)
    if listType == FieldNumListType.Number:
        init_list_num_number_list(list_)
    elif listType == FieldNumListType.Outline:
        # Use ListDef level definitions.
        pass
    elif listType == FieldNumListType.Legal:
        init_list_num_legal_list(list_)
    else:
        raise ArgumentOutOfRangeException("listType")

    return list_


def init_auto_num_legal_list(list: 'List', separator: str, hasTrailingSeparator: bool, numberStyle: NumberStyle) -> None:
    # Use the single boxed separator object.
    sep = separator
    # A null trailing separator formats as an empty string.
    trail = sep if hasTrailingSeparator else ''

    init_field_num_list_level(list, 0, numberStyle, "\x00" + trail)
    init_field_num_list_level(list, 1, numberStyle, "\x00" + sep + "\x01" + trail)
    init_field_num_list_level(list, 2, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + trail)
    init_field_num_list_level(list, 3, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + sep + "\x03" + trail)
    init_field_num_list_level(list, 4, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + sep + "\x03" + sep + "\x04" + trail)
    init_field_num_list_level(list, 5, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + sep + "\x03" + sep + "\x04" + sep + "\x05" + trail)
    init_field_num_list_level(list, 6, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + sep + "\x03" + sep + "\x04" + sep + "\x05" + sep + "\x06" + trail)
    init_field_num_list_level(list, 7, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + sep + "\x03" + sep + "\x04" + sep + "\x05" + sep + "\x06" + sep + "\x07" + trail)
    init_field_num_list_level(list, 8, numberStyle, "\x00" + sep + "\x01" + sep + "\x02" + sep + "\x03" + sep + "\x04" + sep + "\x05" + sep + "\x06" + sep + "\x07" + sep + "\x08" + trail)


def init_auto_num_number_list(list: 'List', separator: str, numberStyle: NumberStyle) -> None:
    init_field_num_list_level(list, 0, numberStyle, "\x00" + separator)
    init_field_num_list_level(list, 1, numberStyle, "\x01" + separator)
    init_field_num_list_level(list, 2, numberStyle, "\x02" + separator)
    init_field_num_list_level(list, 3, numberStyle, "\x03" + separator)
    init_field_num_list_level(list, 4, numberStyle, "\x04" + separator)
    init_field_num_list_level(list, 5, numberStyle, "\x05" + separator)
    init_field_num_list_level(list, 6, numberStyle, "\x06" + separator)
    init_field_num_list_level(list, 7, numberStyle, "\x07" + separator)
    init_field_num_list_level(list, 8, numberStyle, "\x08" + separator)


@overload
def init_field_num_list_level(list: 'List', levelNumber: int, numberStyle: NumberStyle, numberFormat: str, /) -> None: ...
@overload
def init_field_num_list_level(list: 'List', levelNumber: int, numberStyle: NumberStyle, numberFormat: str, useLevelOverride: bool, /) -> None: ...
def init_field_num_list_level(list: 'List', levelNumber: int, numberStyle: NumberStyle, numberFormat: str, useLevelOverride: bool = ..., /) -> None:
    from aspose.words_foss.model.lists.listleveloverride import ListLevelOverride
    from aspose.words_foss.model.lists import listlevelinitializer

    # An argument the caller left out arrives as ...; the four-argument overload passes true.
    if useLevelOverride is ...:
        useLevelOverride = True

    if useLevelOverride:
        level_override = ListLevelOverride(list.document, levelNumber)
        level_override.IsFormatting = True
        list.overrides.add(level_override)

        level = level_override.list_level
    else:
        level = list.list_levels[levelNumber]

    listlevelinitializer.init_number_list_level(level, levelNumber, numberStyle, numberFormat,
        ListLevelAlignment.Left, 0, 0, 0, styleindex.Nil, ListTrailingCharacter.Nothing)


def init_list_num_legal_list(list: 'List') -> None:
    init_field_num_list_level(list, 0, NumberStyle.Arabic, "\x00.")
    init_field_num_list_level(list, 1, NumberStyle.Arabic, "\x00.\x01.")
    init_field_num_list_level(list, 2, NumberStyle.Arabic, "\x00.\x01.\x02.")
    init_field_num_list_level(list, 3, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.")
    init_field_num_list_level(list, 4, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.")
    init_field_num_list_level(list, 5, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.")
    init_field_num_list_level(list, 6, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.")
    init_field_num_list_level(list, 7, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.\x07.")
    init_field_num_list_level(list, 8, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.\x07.\x08.")


def init_list_num_number_list(list: 'List') -> None:
    init_field_num_list_level(list, 0, NumberStyle.Arabic, "\x00)")
    init_field_num_list_level(list, 1, NumberStyle.LowercaseLetter, "\x01)")
    init_field_num_list_level(list, 2, NumberStyle.LowercaseRoman, "\x02)")
    init_field_num_list_level(list, 3, NumberStyle.Arabic, "(\x03)")
    init_field_num_list_level(list, 4, NumberStyle.LowercaseLetter, "(\x04)")
    init_field_num_list_level(list, 5, NumberStyle.LowercaseRoman, "(\x05)")
    init_field_num_list_level(list, 6, NumberStyle.Arabic, "\x06.")
    init_field_num_list_level(list, 7, NumberStyle.LowercaseLetter, "\x07.")
    init_field_num_list_level(list, 8, NumberStyle.LowercaseRoman, "\x08.")