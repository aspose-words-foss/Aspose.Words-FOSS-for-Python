from __future__ import annotations
from aspose.words_foss.model.lists.listfactory_partial_part_1 import create_list, create_single_level_list
from typing import overload

from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listfactory_partial_part_1 import standard_bullet_to_font
    from aspose.words_foss.model.lists import listlevelinitializer
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.lists.listtype import ListType
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    listlevelinitializer = _lazy_import(globals(), 'listlevelinitializer', 'aspose.words_foss.model.lists', 'listlevelinitializer')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    ListType = _lazy_import(globals(), 'ListType', 'aspose.words_foss.model.lists.listtype', 'ListType')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')

SymbolFont: str = "Symbol"
SymbolDiscChar: str = "\uf0b7"
SymbolDisc: str = "\uf0b7"
SymbolDiamondChar: str = "\uf0a8"
SymbolDiamond: str = "\uf0a8"
CourierFont: str = "Courier New"
CourierCircleChar: str = "o"
CourierCircle: str = "o"
WingdingsFont: str = "Wingdings"
WingdingSquareChar: str = "\uf0a7"
WingdingSquare: str = "\uf0a7"
WingdingDiamondsChar: str = "\uf076"
WingdingDiamonds: str = "\uf076"
WingdingArrowHeadChar: str = "\uf0d8"
WingdingArrowHead: str = "\uf0d8"
WingdingTickChar: str = "\uf0fc"
WingdingTick: str = "\uf0fc"


@overload
def create_bullet_default(lists: ListCollection, /) -> List: ...
@overload
def create_bullet_default(lists: ListCollection, firstLevelNumberFormat: str, firstLevelFontName: str, /) -> List: ...
def create_bullet_default(lists: ListCollection, firstLevelNumberFormat: str = ..., firstLevelFontName: str = ..., /) -> List:
    list_ = lists.add_empty(ListType.HybridMultiLevel)
    listlevelinitializer.init_bullet_list_level(list_, 0, SymbolFont, SymbolDisc, 720, 720, -360)
    listlevelinitializer.init_bullet_list_level(list_, 1, CourierFont, CourierCircle, 1440, 1440, -360)
    listlevelinitializer.init_bullet_list_level(list_, 2, WingdingsFont, WingdingSquare, 2160, 2160, -360)
    listlevelinitializer.init_bullet_list_level(list_, 3, SymbolFont, SymbolDisc, 2880, 2880, -360)
    listlevelinitializer.init_bullet_list_level(list_, 4, CourierFont, CourierCircle, 3600, 3600, -360)
    listlevelinitializer.init_bullet_list_level(list_, 5, WingdingsFont, WingdingSquare, 4320, 4320, -360)
    listlevelinitializer.init_bullet_list_level(list_, 6, SymbolFont, SymbolDisc, 5040, 5040, -360)
    listlevelinitializer.init_bullet_list_level(list_, 7, CourierFont, CourierCircle, 5760, 5760, -360)
    listlevelinitializer.init_bullet_list_level(list_, 8, WingdingsFont, WingdingSquare, 6480, 6480, -360)
    if firstLevelNumberFormat is ...:
        return list_
    list_.list_levels[0].number_format = firstLevelNumberFormat
    list_.list_levels[0].run_pr.set_symbol_fonts(firstLevelFontName)
    return list_


@overload
def create_number_default(lists: ListCollection, /) -> List: ...
@overload
def create_number_default(lists: ListCollection, firstLevelNumberStyle: NumberStyle, firstLevelNumberFormat: str, firstLevelAlignment: ListLevelAlignment, /) -> List: ...
def create_number_default(lists: ListCollection, firstLevelNumberStyle: NumberStyle = ..., firstLevelNumberFormat: str = ..., firstLevelAlignment: ListLevelAlignment = ..., /) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.Arabic, "\x00.", ListLevelAlignment.Left, 720, 720, -360)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.LowercaseLetter, "\x01.", ListLevelAlignment.Left, 1440, 1440, -360)
    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.LowercaseRoman, "\x02.", ListLevelAlignment.Right, 2160, 2160, -180)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.Arabic, "\x03.", ListLevelAlignment.Left, 2880, 2880, -360)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.LowercaseLetter, "\x04.", ListLevelAlignment.Left, 3600, 3600, -360)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.LowercaseRoman, "\x05.", ListLevelAlignment.Right, 4320, 4320, -180)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.Arabic, "\x06.", ListLevelAlignment.Left, 5040, 5040, -360)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.LowercaseLetter, "\x07.", ListLevelAlignment.Left, 5760, 5760, -360)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.LowercaseRoman, "\x08.", ListLevelAlignment.Right, 6480, 6480, -180)
    if firstLevelNumberStyle is ...:
        return list_
    list_.list_levels[0].number_style = firstLevelNumberStyle
    list_.list_levels[0].number_format = firstLevelNumberFormat
    list_.list_levels[0].alignment = firstLevelAlignment
    return list_


def create_outline_bullets(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_bullet_list_level(list_, 0, WingdingsFont, WingdingDiamonds, 360, 360, -360)
    listlevelinitializer.init_bullet_list_level(list_, 1, WingdingsFont, WingdingArrowHead, 720, 720, -360)
    listlevelinitializer.init_bullet_list_level(list_, 2, WingdingsFont, WingdingSquare, 1080, 1080, -360)
    listlevelinitializer.init_bullet_list_level(list_, 3, SymbolFont, SymbolDisc, 1440, 1440, -360)
    listlevelinitializer.init_bullet_list_level(list_, 4, SymbolFont, SymbolDiamond, 1800, 1800, -360)
    listlevelinitializer.init_bullet_list_level(list_, 5, WingdingsFont, WingdingArrowHead, 2160, 2160, -360)
    listlevelinitializer.init_bullet_list_level(list_, 6, WingdingsFont, WingdingSquare, 2520, 2520, -360)
    listlevelinitializer.init_bullet_list_level(list_, 7, SymbolFont, SymbolDisc, 2880, 2880, -360)
    listlevelinitializer.init_bullet_list_level(list_, 8, SymbolFont, SymbolDiamond, 3240, 3240, -360)
    return list_


def create_outline_headings_article_section(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.UppercaseRoman, "Article \x00.", ListLevelAlignment.Left, 1800, 0, -0, styleindex.Heading1, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.LeadingZero, "Section \x00.\x01", ListLevelAlignment.Left, 1800, 0, -0, styleindex.Heading2, ListTrailingCharacter.Tab)
    # This is the only level that is set to legal numbering.
    list_.list_levels[1].is_legal = True

    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.LowercaseLetter, "(\x02)", ListLevelAlignment.Left, 720, 720, -432, styleindex.Heading3, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.LowercaseRoman, "(\x03)", ListLevelAlignment.Right, 864, 864, -144, styleindex.Heading4, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.Arabic, "\x04)", ListLevelAlignment.Left, 1008, 1008, -432, styleindex.Heading5, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.LowercaseLetter, "\x05)", ListLevelAlignment.Left, 1152, 1152, -432, styleindex.Heading6, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.LowercaseRoman, "\x06)", ListLevelAlignment.Right, 1296, 1296, -288, styleindex.Heading7, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.LowercaseLetter, "\x07.", ListLevelAlignment.Left, 1440, 1440, -432, styleindex.Heading8, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.LowercaseRoman, "\x08.", ListLevelAlignment.Right, 1584, 1584, -144, styleindex.Heading9, ListTrailingCharacter.Tab)
    return list_


def create_outline_headings_chapter(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.Arabic, "Chapter \x00", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading1, ListTrailingCharacter.Space)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading2, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading3, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading4, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading5, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading6, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading7, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading8, ListTrailingCharacter.Nothing)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.None_, "", ListLevelAlignment.Left, 0, 0, -0, styleindex.Heading9, ListTrailingCharacter.Nothing)
    return list_


def create_outline_headings_legal(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.Arabic, "\x00", ListLevelAlignment.Left, 432, 432, -432, styleindex.Heading1, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.Arabic, "\x00.\x01", ListLevelAlignment.Left, 576, 576, -576, styleindex.Heading2, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.Arabic, "\x00.\x01.\x02", ListLevelAlignment.Left, 720, 720, -720, styleindex.Heading3, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.Arabic, "\x00.\x01.\x02.\x03", ListLevelAlignment.Left, 864, 864, -864, styleindex.Heading4, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04", ListLevelAlignment.Left, 1008, 1008, -1008, styleindex.Heading5, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05", ListLevelAlignment.Left, 1152, 1152, -1152, styleindex.Heading6, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06", ListLevelAlignment.Left, 1296, 1296, -1296, styleindex.Heading7, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.\x07", ListLevelAlignment.Left, 1440, 1440, -1440, styleindex.Heading8, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.\x07.\x08", ListLevelAlignment.Left, 1584, 1584, -1584, styleindex.Heading9, ListTrailingCharacter.Tab)
    return list_


def create_outline_headings_numbers(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.UppercaseRoman, "\x00.", ListLevelAlignment.Left, 360, 0, -0, styleindex.Heading1, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.UppercaseLetter, "\x01.", ListLevelAlignment.Left, 1080, 720, -0, styleindex.Heading2, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.Arabic, "\x02.", ListLevelAlignment.Left, 1800, 1440, -0, styleindex.Heading3, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.LowercaseLetter, "\x03)", ListLevelAlignment.Left, 2520, 2160, -0, styleindex.Heading4, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.Arabic, "(\x04)", ListLevelAlignment.Left, 3240, 2880, -0, styleindex.Heading5, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.LowercaseLetter, "(\x05)", ListLevelAlignment.Left, 3960, 3600, -0, styleindex.Heading6, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.LowercaseRoman, "(\x06)", ListLevelAlignment.Left, 4680, 4320, -0, styleindex.Heading7, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.LowercaseLetter, "(\x07)", ListLevelAlignment.Left, 5400, 5040, -0, styleindex.Heading8, ListTrailingCharacter.Tab)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.LowercaseRoman, "(\x08)", ListLevelAlignment.Left, 6120, 5760, -0, styleindex.Heading9, ListTrailingCharacter.Tab)
    return list_


def create_outline_legal(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.Arabic, "\x00.", ListLevelAlignment.Left, 360, 360, -360)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.Arabic, "\x00.\x01.", ListLevelAlignment.Left, 792, 792, -432)
    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.Arabic, "\x00.\x01.\x02.", ListLevelAlignment.Left, 1440, 1224, -504)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.", ListLevelAlignment.Left, 1800, 1728, -648)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.", ListLevelAlignment.Left, 2520, 2232, -792)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.", ListLevelAlignment.Left, 2880, 2736, -936)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.", ListLevelAlignment.Left, 3600, 3240, -1080)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.\x07.", ListLevelAlignment.Left, 3960, 3744, -1224)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.Arabic, "\x00.\x01.\x02.\x03.\x04.\x05.\x06.\x07.\x08.", ListLevelAlignment.Left, 4680, 4320, -1440)
    return list_


def create_outline_numbers(lists: ListCollection) -> List:
    list_ = lists.add_empty(ListType.MultiLevel)
    listlevelinitializer.init_number_list_level(list_, 0, NumberStyle.Arabic, "\x00)", ListLevelAlignment.Left, 360, 360, -360)
    listlevelinitializer.init_number_list_level(list_, 1, NumberStyle.LowercaseLetter, "\x01)", ListLevelAlignment.Left, 720, 720, -360)
    listlevelinitializer.init_number_list_level(list_, 2, NumberStyle.LowercaseRoman, "\x02)", ListLevelAlignment.Left, 1080, 1080, -360)
    listlevelinitializer.init_number_list_level(list_, 3, NumberStyle.Arabic, "(\x03)", ListLevelAlignment.Left, 1440, 1440, -360)
    listlevelinitializer.init_number_list_level(list_, 4, NumberStyle.LowercaseLetter, "(\x04)", ListLevelAlignment.Left, 1800, 1800, -360)
    listlevelinitializer.init_number_list_level(list_, 5, NumberStyle.LowercaseRoman, "(\x05)", ListLevelAlignment.Left, 2160, 2160, -360)
    listlevelinitializer.init_number_list_level(list_, 6, NumberStyle.Arabic, "\x06.", ListLevelAlignment.Left, 2520, 2520, -360)
    listlevelinitializer.init_number_list_level(list_, 7, NumberStyle.LowercaseLetter, "\x07.", ListLevelAlignment.Left, 2880, 2880, -360)
    listlevelinitializer.init_number_list_level(list_, 8, NumberStyle.LowercaseRoman, "\x08.", ListLevelAlignment.Left, 3240, 3240, -360)
    return list_


def create_single_level_bullet_list(lists: ListCollection, numberFormat: str, fontName: str) -> List:
    list_ = lists.add_empty(ListType.SingleLevel)

    listlevelinitializer.init_bullet_list_level(list_, 0, fontName, numberFormat, 720, 720, -360)

    return list_


def create_single_level_number_list(lists: ListCollection, numberStyle: NumberStyle, numberFormat: str, alignment: ListLevelAlignment) -> List:
    list_ = lists.add_empty(ListType.SingleLevel)

    listlevelinitializer.init_number_list_level(list_, 0, numberStyle, numberFormat, alignment, 720, 720, -360)

    return list_