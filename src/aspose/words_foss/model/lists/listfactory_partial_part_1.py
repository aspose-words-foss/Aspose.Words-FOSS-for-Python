from __future__ import annotations

from aspose.words_foss.model.lists.list import List
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.model.lists.listcollection import ListCollection
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTemplate = _lazy_import(globals(), 'ListTemplate', 'aspose.words_foss.model.lists.listtemplate', 'ListTemplate')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')


def create_list(lists: ListCollection, template: ListTemplate) -> List:
    from aspose.words_foss.model.lists import listfactory

    match template:
        case ListTemplate.BulletDefault:
            return listfactory.create_bullet_default(lists)
        case ListTemplate.BulletCircle:
            return listfactory.create_bullet_default(
                lists, listfactory.CourierCircle, listfactory.CourierFont)
        case ListTemplate.BulletSquare:
            return listfactory.create_bullet_default(
                lists, listfactory.WingdingSquare, listfactory.WingdingsFont)
        case ListTemplate.BulletDiamonds:
            return listfactory.create_bullet_default(
                lists, listfactory.WingdingDiamonds, listfactory.WingdingsFont)
        case ListTemplate.BulletArrowHead:
            return listfactory.create_bullet_default(
                lists, listfactory.WingdingArrowHead, listfactory.WingdingsFont)
        case ListTemplate.BulletTick:
            return listfactory.create_bullet_default(
                lists, listfactory.WingdingTick, listfactory.WingdingsFont)
        case ListTemplate.NumberDefault:
            return listfactory.create_number_default(lists)
        case ListTemplate.NumberArabicParenthesis:
            return listfactory.create_number_default(
                lists, NumberStyle.Arabic, "\x00)", ListLevelAlignment.Left)
        case ListTemplate.NumberUppercaseRomanDot:
            return listfactory.create_number_default(
                lists, NumberStyle.UppercaseRoman, "\x00.", ListLevelAlignment.Right)
        case ListTemplate.NumberUppercaseLetterDot:
            return listfactory.create_number_default(
                lists, NumberStyle.UppercaseLetter, "\x00.", ListLevelAlignment.Left)
        case ListTemplate.NumberLowercaseLetterParenthesis:
            return listfactory.create_number_default(
                lists, NumberStyle.LowercaseLetter, "\x00)", ListLevelAlignment.Left)
        case ListTemplate.NumberLowercaseLetterDot:
            return listfactory.create_number_default(
                lists, NumberStyle.LowercaseLetter, "\x00.", ListLevelAlignment.Left)
        case ListTemplate.NumberLowercaseRomanDot:
            return listfactory.create_number_default(
                lists, NumberStyle.LowercaseRoman, "\x00.", ListLevelAlignment.Right)
        case ListTemplate.OutlineNumbers:
            return listfactory.create_outline_numbers(lists)
        case ListTemplate.OutlineLegal:
            return listfactory.create_outline_legal(lists)
        case ListTemplate.OutlineBullets:
            return listfactory.create_outline_bullets(lists)
        case ListTemplate.OutlineHeadingsArticleSection:
            return listfactory.create_outline_headings_article_section(lists)
        case ListTemplate.OutlineHeadingsLegal:
            return listfactory.create_outline_headings_legal(lists)
        case ListTemplate.OutlineHeadingsNumbers:
            return listfactory.create_outline_headings_numbers(lists)
        case ListTemplate.OutlineHeadingsChapter:
            return listfactory.create_outline_headings_chapter(lists)
        case _:
            raise ArgumentException("template")


def create_single_level_list(lists: ListCollection, template: ListTemplate) -> List:
    from aspose.words_foss.model.lists import listfactory

    match template:
        case ListTemplate.BulletDefault:
            return listfactory.create_single_level_bullet_list(
                lists, listfactory.SymbolDisc, listfactory.SymbolFont)
        case ListTemplate.BulletCircle:
            return listfactory.create_single_level_bullet_list(
                lists, listfactory.CourierCircle, listfactory.CourierFont)
        case ListTemplate.BulletSquare:
            return listfactory.create_single_level_bullet_list(
                lists, listfactory.WingdingSquare, listfactory.WingdingsFont)
        case ListTemplate.BulletDiamonds:
            return listfactory.create_single_level_bullet_list(
                lists, listfactory.WingdingDiamonds, listfactory.WingdingsFont)
        case ListTemplate.BulletArrowHead:
            return listfactory.create_single_level_bullet_list(
                lists, listfactory.WingdingArrowHead, listfactory.WingdingsFont)
        case ListTemplate.BulletTick:
            return listfactory.create_single_level_bullet_list(
                lists, listfactory.WingdingTick, listfactory.WingdingsFont)
        case ListTemplate.NumberDefault:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.Arabic, "\x00.", ListLevelAlignment.Left)
        case ListTemplate.NumberArabicParenthesis:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.Arabic, "\x00)", ListLevelAlignment.Left)
        case ListTemplate.NumberUppercaseRomanDot:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.UppercaseRoman, "\x00.", ListLevelAlignment.Right)
        case ListTemplate.NumberUppercaseLetterDot:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.UppercaseLetter, "\x00.", ListLevelAlignment.Left)
        case ListTemplate.NumberLowercaseLetterParenthesis:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.LowercaseLetter, "\x00)", ListLevelAlignment.Left)
        case ListTemplate.NumberLowercaseLetterDot:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.LowercaseLetter, "\x00.", ListLevelAlignment.Left)
        case ListTemplate.NumberLowercaseRomanDot:
            return listfactory.create_single_level_number_list(
                lists, NumberStyle.LowercaseRoman, "\x00.", ListLevelAlignment.Right)
        case _:
            raise ArgumentException(
                "Unable to apply the outline template to a single level list.", "template")


def standard_bullet_to_font(bullet: str) -> str:
    from aspose.words_foss.model.lists import listfactory

    match bullet:
        case listfactory.SymbolDiscChar | listfactory.SymbolDiamondChar:
            return listfactory.SymbolFont
        case listfactory.CourierCircleChar:
            return listfactory.CourierFont
        case (
            listfactory.WingdingSquareChar
            | listfactory.WingdingDiamondsChar
            | listfactory.WingdingArrowHeadChar
            | listfactory.WingdingTickChar
        ):
            return listfactory.WingdingsFont
        case _:
            return None