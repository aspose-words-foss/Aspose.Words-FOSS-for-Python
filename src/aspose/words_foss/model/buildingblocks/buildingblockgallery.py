# generated from process group buildingblockgallery
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class BuildingBlockGallery(IntEnum):

    ALL = 0
    All = ALL
    AUTO_TEXT = 1
    AutoText = AUTO_TEXT
    BIBLIOGRAPHY = 2
    Bibliography = BIBLIOGRAPHY
    COVER_PAGE = 3
    CoverPage = COVER_PAGE
    CUSTOM_AUTO_TEXT = 4
    CustomAutoText = CUSTOM_AUTO_TEXT
    CUSTOM_BIBLIOGRAPHY = 5
    CustomBibliography = CUSTOM_BIBLIOGRAPHY
    CUSTOM_COVER_PAGE = 6
    CustomCoverPage = CUSTOM_COVER_PAGE
    CUSTOM_EQUATIONS = 7
    CustomEquations = CUSTOM_EQUATIONS
    CUSTOM_FOOTERS = 8
    CustomFooters = CUSTOM_FOOTERS
    CUSTOM_HEADERS = 9
    CustomHeaders = CUSTOM_HEADERS
    CUSTOM1 = 10
    Custom1 = CUSTOM1
    CUSTOM2 = 11
    Custom2 = CUSTOM2
    CUSTOM3 = 12
    Custom3 = CUSTOM3
    CUSTOM4 = 13
    Custom4 = CUSTOM4
    CUSTOM5 = 14
    Custom5 = CUSTOM5
    CUSTOM_PAGE_NUMBER = 15
    CustomPageNumber = CUSTOM_PAGE_NUMBER
    CUSTOM_PAGE_NUMBER_AT_BOTTOM = 16
    CustomPageNumberAtBottom = CUSTOM_PAGE_NUMBER_AT_BOTTOM
    CUSTOM_PAGE_NUMBER_AT_MARGIN = 17
    CustomPageNumberAtMargin = CUSTOM_PAGE_NUMBER_AT_MARGIN
    CUSTOM_PAGE_NUMBER_AT_TOP = 18
    CustomPageNumberAtTop = CUSTOM_PAGE_NUMBER_AT_TOP
    CUSTOM_QUICK_PARTS = 19
    CustomQuickParts = CUSTOM_QUICK_PARTS
    CUSTOM_TABLE_OF_CONTENTS = 20
    CustomTableOfContents = CUSTOM_TABLE_OF_CONTENTS
    CUSTOM_TABLES = 21
    CustomTables = CUSTOM_TABLES
    CUSTOM_TEXT_BOX = 22
    CustomTextBox = CUSTOM_TEXT_BOX
    CUSTOM_WATERMARKS = 23
    CustomWatermarks = CUSTOM_WATERMARKS
    NO_GALLERY = 24
    NoGallery = NO_GALLERY
    QUICK_PARTS = 25
    QuickParts = QUICK_PARTS
    EQUATIONS = 26
    Equations = EQUATIONS
    FOOTERS = 27
    Footers = FOOTERS
    HEADERS = 28
    Headers = HEADERS
    PAGE_NUMBER = 29
    PageNumber = PAGE_NUMBER
    PAGE_NUMBER_AT_BOTTOM = 30
    PageNumberAtBottom = PAGE_NUMBER_AT_BOTTOM
    PAGE_NUMBER_AT_MARGIN = 31
    PageNumberAtMargin = PAGE_NUMBER_AT_MARGIN
    PAGE_NUMBER_AT_TOP = 32
    PageNumberAtTop = PAGE_NUMBER_AT_TOP
    STRUCTURED_DOCUMENT_TAG_PLACEHOLDER_TEXT = 33
    StructuredDocumentTagPlaceholderText = STRUCTURED_DOCUMENT_TAG_PLACEHOLDER_TEXT
    TABLE_OF_CONTENTS = 34
    TableOfContents = TABLE_OF_CONTENTS
    TABLES = 35
    Tables = TABLES
    TEXT_BOX = 36
    TextBox = TEXT_BOX
    WATERMARKS = 37
    Watermarks = WATERMARKS
    DEFAULT = 0
    Default = DEFAULT

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


BuildingBlockGallery.name = _api.names({'ALL': 'All', 'AUTO_TEXT': 'AutoText', 'BIBLIOGRAPHY': 'Bibliography', 'COVER_PAGE': 'CoverPage', 'CUSTOM1': 'Custom1', 'CUSTOM2': 'Custom2', 'CUSTOM3': 'Custom3', 'CUSTOM4': 'Custom4', 'CUSTOM5': 'Custom5', 'CUSTOM_AUTO_TEXT': 'CustomAutoText', 'CUSTOM_BIBLIOGRAPHY': 'CustomBibliography', 'CUSTOM_COVER_PAGE': 'CustomCoverPage', 'CUSTOM_EQUATIONS': 'CustomEquations', 'CUSTOM_FOOTERS': 'CustomFooters', 'CUSTOM_HEADERS': 'CustomHeaders', 'CUSTOM_PAGE_NUMBER': 'CustomPageNumber', 'CUSTOM_PAGE_NUMBER_AT_BOTTOM': 'CustomPageNumberAtBottom', 'CUSTOM_PAGE_NUMBER_AT_MARGIN': 'CustomPageNumberAtMargin', 'CUSTOM_PAGE_NUMBER_AT_TOP': 'CustomPageNumberAtTop', 'CUSTOM_QUICK_PARTS': 'CustomQuickParts', 'CUSTOM_TABLE_OF_CONTENTS': 'CustomTableOfContents', 'CUSTOM_TABLES': 'CustomTables', 'CUSTOM_TEXT_BOX': 'CustomTextBox', 'CUSTOM_WATERMARKS': 'CustomWatermarks', 'DEFAULT': 'Default', 'EQUATIONS': 'Equations', 'FOOTERS': 'Footers', 'HEADERS': 'Headers', 'NO_GALLERY': 'NoGallery', 'PAGE_NUMBER': 'PageNumber', 'PAGE_NUMBER_AT_BOTTOM': 'PageNumberAtBottom', 'PAGE_NUMBER_AT_MARGIN': 'PageNumberAtMargin', 'PAGE_NUMBER_AT_TOP': 'PageNumberAtTop', 'QUICK_PARTS': 'QuickParts', 'STRUCTURED_DOCUMENT_TAG_PLACEHOLDER_TEXT': 'StructuredDocumentTagPlaceholderText', 'TABLE_OF_CONTENTS': 'TableOfContents', 'TABLES': 'Tables', 'TEXT_BOX': 'TextBox', 'WATERMARKS': 'Watermarks'})
