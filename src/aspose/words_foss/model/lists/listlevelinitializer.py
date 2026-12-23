from __future__ import annotations
from typing import overload

from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
    from aspose.words_foss.model.text.tabstop import TabStop
    from aspose.words_foss.model.text.tabstopcollection import TabStopCollection
else:
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')
    TabStop = _lazy_import(globals(), 'TabStop', 'aspose.words_foss.model.text.tabstop', 'TabStop')
    TabStopCollection = _lazy_import(globals(), 'TabStopCollection', 'aspose.words_foss.model.text.tabstopcollection', 'TabStopCollection')


@overload
def init_bullet_list_level(list: List, levelNumber: int, fontName: str, bullet: str, tabPosition: int, leftIndent: int, firstLineIndent: int, /) -> None: ...
@overload
def init_bullet_list_level(level: ListLevel, levelNumber: int, fontName: str, bullet: str, tabPosition: int, leftIndent: int, firstLineIndent: int, /) -> None: ...
def init_bullet_list_level(list: List | ListLevel, levelNumber: int, fontName: str, bullet: str, tabPosition: int, leftIndent: int, firstLineIndent: int, /) -> None:
    if isinstance(list, List):
        level = list.list_levels[levelNumber]
    else:
        level = list

    # Set list level properties
    level.start_at = 1
    level.number_style = NumberStyle.Bullet
    level.number_format = bullet
    level.alignment = ListLevelAlignment.Left
    level.trailing_character = ListTrailingCharacter.Tab
    level.legacy_space = -firstLineIndent
    level.legacy_prev = True
    level.para_style_istd = styleindex.Nil
    level.restart_after_level = levelNumber - 1

    # Set list level paragraph properties
    level.para_pr.left_indent = leftIndent
    level.para_pr.first_line_indent = firstLineIndent

    tab_stops = TabStopCollection()
    tab_stops.has_tolerances = True  # This is what MS Word does.
    level.para_pr.tab_stops = tab_stops

    tab_stop = TabStop(tabPosition, TabAlignment.List, TabLeader.None_)
    tab_stops.add(tab_stop)

    # Set list level font properties
    level.run_pr.set_symbol_fonts(fontName)


def init_none_list_level(level: ListLevel, levelNumber: int) -> None:
    level.start_at = 0
    level.number_style = NumberStyle.None_
    level.number_format = ""
    level.alignment = ListLevelAlignment.Left
    level.trailing_character = ListTrailingCharacter.Tab

    level.is_legal = False
    level.legacy_space = 0
    level.legacy_indent = 0
    level.legacy_prev = False
    level.IsTentative = False
    level.legacy_prev_space = False
    level.restart_after_level = levelNumber - 1

    level.run_pr.clear()

    level.para_pr.clear()

    tab_stops = TabStopCollection()
    level.para_pr.tab_stops = tab_stops

    tab_stop = TabStop(360, TabAlignment.List, TabLeader.None_)
    tab_stops.add(tab_stop)


@overload
def init_number_list_level(list: List, levelNumber: int, numberStyle: NumberStyle, numberFormat: str, alignment: ListLevelAlignment, tabPosition: int, leftIndent: int, firstLineIndent: int, /) -> None: ...
@overload
def init_number_list_level(list: List, levelNumber: int, numberStyle: NumberStyle, numberFormat: str, alignment: ListLevelAlignment, tabPosition: int, leftIndent: int, firstLineIndent: int, linkedParagraphStyleIstd: int, trailingCharacter: ListTrailingCharacter, /) -> None: ...
@overload
def init_number_list_level(level: ListLevel, levelNumber: int, numberStyle: NumberStyle, numberFormat: str, alignment: ListLevelAlignment, tabPosition: int, leftIndent: int, firstLineIndent: int, linkedParagraphStyleIstd: int, trailingCharacter: ListTrailingCharacter, /) -> None: ...
@overload
def init_number_list_level(level: ListLevel, levelNumber: int, startAt: int, numberStyle: NumberStyle, numberFormat: str, alignment: ListLevelAlignment, tabPosition: int, leftIndent: int, firstLineIndent: int, linkedParagraphStyleIstd: int, trailingCharacter: ListTrailingCharacter, /) -> None: ...
def init_number_list_level(list: List | ListLevel, levelNumber: int, numberStyle: NumberStyle | int, numberFormat: str | NumberStyle, alignment: ListLevelAlignment | str, tabPosition: int | ListLevelAlignment, leftIndent: int, firstLineIndent: int, linkedParagraphStyleIstd: int = ..., trailingCharacter: ListTrailingCharacter | int = ..., trailingCharacter_11: ListTrailingCharacter = ..., /) -> None:
    if trailingCharacter_11 is not ...:
        # The overload with startAt: the arguments from numberStyle on are one place later.
        level = list
        start_at = numberStyle
        number_style = numberFormat
        number_format = alignment
        align = tabPosition
        tab_position = leftIndent
        left_indent = firstLineIndent
        first_line_indent = linkedParagraphStyleIstd
        linked_style_istd = trailingCharacter
        trailing_character = trailingCharacter_11
    else:
        if linkedParagraphStyleIstd is ...:
            linkedParagraphStyleIstd = styleindex.Nil
        if trailingCharacter is ...:
            trailingCharacter = ListTrailingCharacter.Tab
        if isinstance(list, List):
            level = list.list_levels[levelNumber]
        else:
            level = list
        start_at = 1
        number_style = numberStyle
        number_format = numberFormat
        align = alignment
        tab_position = tabPosition
        left_indent = leftIndent
        first_line_indent = firstLineIndent
        linked_style_istd = linkedParagraphStyleIstd
        trailing_character = trailingCharacter

    level.start_at = start_at
    level.number_style = number_style
    level.number_format = number_format
    level.alignment = align
    level.trailing_character = trailing_character
    level.legacy_space = -first_line_indent
    level.legacy_prev = True
    level.para_style_istd = linked_style_istd
    level.restart_after_level = levelNumber - 1

    # Set list level paragraph properties
    level.para_pr.left_indent = left_indent
    level.para_pr.first_line_indent = first_line_indent

    tab_stops = TabStopCollection()
    tab_stops.has_tolerances = True  # This is what MS Word does.
    level.para_pr.tab_stops = tab_stops

    if trailing_character == ListTrailingCharacter.Tab:
        tab_stop = TabStop(tab_position, TabAlignment.List, TabLeader.None_)
        tab_stops.add(tab_stop)