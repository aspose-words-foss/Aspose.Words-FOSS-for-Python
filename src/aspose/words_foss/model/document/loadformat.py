# generated from process group loadformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class LoadFormat(IntEnum):

    AUTO = 0
    Auto = AUTO
    MS_WORKS = 8
    MsWorks = MS_WORKS
    DOC = 10
    Doc = DOC
    DOT = 11
    Dot = DOT
    DOC_PRE_WORD60 = 12
    DocPreWord60 = DOC_PRE_WORD60
    DOCX = 20
    Docx = DOCX
    DOCM = 21
    Docm = DOCM
    DOTX = 22
    Dotx = DOTX
    DOTM = 23
    Dotm = DOTM
    FLAT_OPC = 24
    FlatOpc = FLAT_OPC
    FLAT_OPC_MACRO_ENABLED = 25
    FlatOpcMacroEnabled = FLAT_OPC_MACRO_ENABLED
    FLAT_OPC_TEMPLATE = 26
    FlatOpcTemplate = FLAT_OPC_TEMPLATE
    FLAT_OPC_TEMPLATE_MACRO_ENABLED = 27
    FlatOpcTemplateMacroEnabled = FLAT_OPC_TEMPLATE_MACRO_ENABLED
    RTF = 30
    Rtf = RTF
    WORD_ML = 31
    WordML = WORD_ML
    HTML = 50
    Html = HTML
    MHTML = 51
    Mhtml = MHTML
    MOBI = 52
    Mobi = MOBI
    CHM = 53
    Chm = CHM
    AZW3 = 54
    Azw3 = AZW3
    EPUB = 55
    Epub = EPUB
    ODT = 60
    Odt = ODT
    OTT = 61
    Ott = OTT
    TEXT = 62
    Text = TEXT
    MARKDOWN = 63
    Markdown = MARKDOWN
    PDF = 64
    Pdf = PDF
    XML = 65
    Xml = XML
    UNKNOWN = 255
    Unknown = UNKNOWN

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


LoadFormat.name = _api.names({'AUTO': 'Auto', 'AZW3': 'Azw3', 'CHM': 'Chm', 'DOC': 'Doc', 'DOC_PRE_WORD60': 'DocPreWord60', 'DOCM': 'Docm', 'DOCX': 'Docx', 'DOT': 'Dot', 'DOTM': 'Dotm', 'DOTX': 'Dotx', 'EPUB': 'Epub', 'FLAT_OPC': 'FlatOpc', 'FLAT_OPC_MACRO_ENABLED': 'FlatOpcMacroEnabled', 'FLAT_OPC_TEMPLATE': 'FlatOpcTemplate', 'FLAT_OPC_TEMPLATE_MACRO_ENABLED': 'FlatOpcTemplateMacroEnabled', 'HTML': 'Html', 'MARKDOWN': 'Markdown', 'MHTML': 'Mhtml', 'MOBI': 'Mobi', 'MS_WORKS': 'MsWorks', 'ODT': 'Odt', 'OTT': 'Ott', 'PDF': 'Pdf', 'RTF': 'Rtf', 'TEXT': 'Text', 'UNKNOWN': 'Unknown', 'WORD_ML': 'WordML', 'XML': 'Xml'})
