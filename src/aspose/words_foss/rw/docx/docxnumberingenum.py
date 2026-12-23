from __future__ import annotations
from aspose.foundation.collections.bidirectionalmaps.stringtointbidirectionalmap import StringToIntBidirectionalMap
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
else:
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')


__list_trailing_character_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()
__list_type_map: StringToIntBidirectionalMap = StringToIntBidirectionalMap()


def _static_init() -> None:
    __list_type_map.add_entry("singleLevel", int(ListType.SingleLevel))
    __list_type_map.add_entry("multilevel", int(ListType.MultiLevel))
    __list_type_map.add_entry("hybridMultilevel", int(ListType.HybridMultiLevel))

    __list_trailing_character_map.add_entry("tab", int(ListTrailingCharacter.Tab))
    __list_trailing_character_map.add_entry("space", int(ListTrailingCharacter.Space))
    __list_trailing_character_map.add_entry("nothing", int(ListTrailingCharacter.Nothing))


def docx_to_list_level_alignment(value: str, complianceInfo: OoxmlComplianceInfo) -> ListLevelAlignment:
    if value == "left":
        return ListLevelAlignment.Left
    if value == "start":
        complianceInfo.mark_as_iso_transitional()
        return ListLevelAlignment.Left
    if value == "center":
        return ListLevelAlignment.Center
    if value == "right":
        return ListLevelAlignment.Right
    if value == "end":
        complianceInfo.mark_as_iso_transitional()
        return ListLevelAlignment.Right
    return ListLevelAlignment.Left


def docx_to_list_trailing_character(value: str) -> ListTrailingCharacter:
    return ListTrailingCharacter(__list_trailing_character_map.get_value(value, int(ListTrailingCharacter.Tab)))


def docx_to_list_type(value: str) -> ListType:
    # WORDSNET-26739 An incorrect value in the WML file, we need to default to multi-level list to read such files reliably.
    return ListType(__list_type_map.get_value(value, int(ListType.HybridMultiLevel)))


def list_level_alignment_to_docx(value: ListLevelAlignment, isIsoStrict: bool) -> str:
    if value == ListLevelAlignment.Left:
        return "start" if isIsoStrict else "left"
    if value == ListLevelAlignment.Center:
        return "center"
    if value == ListLevelAlignment.Right:
        return "end" if isIsoStrict else "right"
    return ""


def list_trailing_character_to_docx(value: ListTrailingCharacter) -> str:
    return __list_trailing_character_map.get_value(int(value), "")


def list_type_to_docx(value: ListType) -> str:
    return __list_type_map.get_value(int(value), "")


_static_init()