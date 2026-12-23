# generated from process group storytype
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class StoryType(IntEnum):

    NONE = 0
    None_ = NONE
    MAIN_TEXT = 1
    MainText = MAIN_TEXT
    FOOTNOTES = 2
    Footnotes = FOOTNOTES
    ENDNOTES = 3
    Endnotes = ENDNOTES
    COMMENTS = 4
    Comments = COMMENTS
    TEXTBOX = 5
    Textbox = TEXTBOX
    EVEN_PAGES_HEADER = 6
    EvenPagesHeader = EVEN_PAGES_HEADER
    PRIMARY_HEADER = 7
    PrimaryHeader = PRIMARY_HEADER
    EVEN_PAGES_FOOTER = 8
    EvenPagesFooter = EVEN_PAGES_FOOTER
    PRIMARY_FOOTER = 9
    PrimaryFooter = PRIMARY_FOOTER
    FIRST_PAGE_HEADER = 10
    FirstPageHeader = FIRST_PAGE_HEADER
    FIRST_PAGE_FOOTER = 11
    FirstPageFooter = FIRST_PAGE_FOOTER
    FOOTNOTE_SEPARATOR = 12
    FootnoteSeparator = FOOTNOTE_SEPARATOR
    FOOTNOTE_CONTINUATION_SEPARATOR = 13
    FootnoteContinuationSeparator = FOOTNOTE_CONTINUATION_SEPARATOR
    FOOTNOTE_CONTINUATION_NOTICE = 14
    FootnoteContinuationNotice = FOOTNOTE_CONTINUATION_NOTICE
    ENDNOTE_SEPARATOR = 15
    EndnoteSeparator = ENDNOTE_SEPARATOR
    ENDNOTE_CONTINUATION_SEPARATOR = 16
    EndnoteContinuationSeparator = ENDNOTE_CONTINUATION_SEPARATOR
    ENDNOTE_CONTINUATION_NOTICE = 17
    EndnoteContinuationNotice = ENDNOTE_CONTINUATION_NOTICE

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


StoryType.name = _api.names({'COMMENTS': 'Comments', 'ENDNOTE_CONTINUATION_NOTICE': 'EndnoteContinuationNotice', 'ENDNOTE_CONTINUATION_SEPARATOR': 'EndnoteContinuationSeparator', 'ENDNOTE_SEPARATOR': 'EndnoteSeparator', 'ENDNOTES': 'Endnotes', 'EVEN_PAGES_FOOTER': 'EvenPagesFooter', 'EVEN_PAGES_HEADER': 'EvenPagesHeader', 'FIRST_PAGE_FOOTER': 'FirstPageFooter', 'FIRST_PAGE_HEADER': 'FirstPageHeader', 'FOOTNOTE_CONTINUATION_NOTICE': 'FootnoteContinuationNotice', 'FOOTNOTE_CONTINUATION_SEPARATOR': 'FootnoteContinuationSeparator', 'FOOTNOTE_SEPARATOR': 'FootnoteSeparator', 'FOOTNOTES': 'Footnotes', 'MAIN_TEXT': 'MainText', 'NONE': 'None_', 'PRIMARY_FOOTER': 'PrimaryFooter', 'PRIMARY_HEADER': 'PrimaryHeader', 'TEXTBOX': 'Textbox'})
