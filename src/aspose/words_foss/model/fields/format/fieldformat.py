from __future__ import annotations
from aspose.words_foss.model.fields.format.fieldformat_partial_part_1 import FieldFormat_partial_part_1
from typing import TYPE_CHECKING

from aspose.words_foss.model.lists.ilistlabelbuildbehaviour import IListLabelBuildBehaviour
from aspose.words_foss.model.sections.section import Section
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.lists.listlabelutil import ListLabelUtil
    from aspose.words_foss.model.sections.chapterpageseparator import ChapterPageSeparator
    from aspose.words_foss.model.numbering.numberstyle import NumberStyle
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    ListLabelUtil = _lazy_import(globals(), 'ListLabelUtil', 'aspose.words_foss.model.lists.listlabelutil', 'ListLabelUtil')
    ChapterPageSeparator = _lazy_import(globals(), 'ChapterPageSeparator', 'aspose.words_foss.model.sections.chapterpageseparator', 'ChapterPageSeparator')
    NumberStyle = _lazy_import(globals(), 'NumberStyle', 'aspose.words_foss.model.numbering.numberstyle', 'NumberStyle')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.fields.format.generalformatcollection import GeneralFormatCollection


class FieldFormat(FieldFormat_partial_part_1):
    NumericFormatSwitch: str = "\\#"
    DateTimeFormatSwitch: str = "\\@"
    GeneralFormatSwitch: str = "\\*"

    __general_formats: "GeneralFormatCollection" = None

    def __init__(self, field: "Field") -> None:
        self.__field: "Field" = field

    def get_chapter_number(self, formatSection: Section) -> str:
        from aspose.words_foss.model.fields.format.chaptertitleparagraphfinder import ChapterTitleParagraphFinder

        # If a chapter number should not be added to a page number, simply return null.
        if formatSection.sect_pr.heading_level_for_chapter_final == 0:
            return None

        # Find the corresponding chapter title paragraph and if it is found, use it to generate a chapter number to return.
        chapter_title_paragraph = ChapterTitleParagraphFinder.find_chapter_title_paragraph(
            self.__field, formatSection)

        if chapter_title_paragraph is not None:
            return ListLabelUtil.build_list_label(
                chapter_title_paragraph.list_label.number_state_final,
                FieldFormat.FieldFormatListLabelBuildBehaviour())
        return None

    @staticmethod
    def get_chapter_page_separator_char(separator: ChapterPageSeparator) -> str:
        if separator == ChapterPageSeparator.Hyphen:
            return '-'
        if separator == ChapterPageSeparator.Period:
            return '.'
        if separator == ChapterPageSeparator.Colon:
            return ':'
        if separator == ChapterPageSeparator.EmDash:
            return '\u2014'
        if separator == ChapterPageSeparator.EnDash:
            return '\u2013'
        raise ArgumentOutOfRangeException("separator")

    class FieldFormatListLabelBuildBehaviour(IListLabelBuildBehaviour):
        __list_label_length_at_last_list_number: int = 0

        def finalize_list_label_length(self, listLabelLength: int) -> int:
            return self.__list_label_length_at_last_list_number

        def normalize_number_style(self, numberStyle: NumberStyle) -> NumberStyle:
            if numberStyle in (NumberStyle.Number, NumberStyle.Ordinal, NumberStyle.OrdinalText):
                return NumberStyle.Arabic
            return numberStyle

        def notify_list_number_appended(self, listLabelLength: int) -> None:
            self.__list_label_length_at_last_list_number = listLabelLength

        def should_append_not_list_number_char(self, c: str) -> bool:
            return self.__list_label_length_at_last_list_number != 0