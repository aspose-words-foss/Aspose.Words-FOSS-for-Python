# generated from process group saveformat
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class SaveFormat(IntEnum):

    UNKNOWN = 0
    Unknown = UNKNOWN
    DOC = 10
    Doc = DOC
    DOT = 11
    Dot = DOT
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
    PDF = 40
    Pdf = PDF
    XPS = 41
    Xps = XPS
    XAML_FIXED = 42
    XamlFixed = XAML_FIXED
    SVG = 44
    Svg = SVG
    HTML_FIXED = 45
    HtmlFixed = HTML_FIXED
    OPEN_XPS = 46
    OpenXps = OPEN_XPS
    PS = 47
    Ps = PS
    PCL = 48
    Pcl = PCL
    HTML = 50
    Html = HTML
    MHTML = 51
    Mhtml = MHTML
    EPUB = 52
    Epub = EPUB
    AZW3 = 53
    Azw3 = AZW3
    MOBI = 54
    Mobi = MOBI
    ODT = 60
    Odt = ODT
    OTT = 61
    Ott = OTT
    TEXT = 70
    Text = TEXT
    XAML_FLOW = 71
    XamlFlow = XAML_FLOW
    XAML_FLOW_PACK = 72
    XamlFlowPack = XAML_FLOW_PACK
    MARKDOWN = 73
    Markdown = MARKDOWN
    XLSX = 80
    Xlsx = XLSX
    DOCLING = 81
    Docling = DOCLING
    TIFF = 100
    Tiff = TIFF
    PNG = 101
    Png = PNG
    BMP = 102
    Bmp = BMP
    EMF = 103
    Emf = EMF
    JPEG = 104
    Jpeg = JPEG
    GIF = 105
    Gif = GIF
    EPS = 106
    Eps = EPS
    WEB_P = 107
    WebP = WEB_P

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


SaveFormat.name = _api.names({'AZW3': 'Azw3', 'BMP': 'Bmp', 'DOC': 'Doc', 'DOCLING': 'Docling', 'DOCM': 'Docm', 'DOCX': 'Docx', 'DOT': 'Dot', 'DOTM': 'Dotm', 'DOTX': 'Dotx', 'EMF': 'Emf', 'EPS': 'Eps', 'EPUB': 'Epub', 'FLAT_OPC': 'FlatOpc', 'FLAT_OPC_MACRO_ENABLED': 'FlatOpcMacroEnabled', 'FLAT_OPC_TEMPLATE': 'FlatOpcTemplate', 'FLAT_OPC_TEMPLATE_MACRO_ENABLED': 'FlatOpcTemplateMacroEnabled', 'GIF': 'Gif', 'HTML': 'Html', 'HTML_FIXED': 'HtmlFixed', 'JPEG': 'Jpeg', 'MARKDOWN': 'Markdown', 'MHTML': 'Mhtml', 'MOBI': 'Mobi', 'ODT': 'Odt', 'OPEN_XPS': 'OpenXps', 'OTT': 'Ott', 'PCL': 'Pcl', 'PDF': 'Pdf', 'PNG': 'Png', 'PS': 'Ps', 'RTF': 'Rtf', 'SVG': 'Svg', 'TEXT': 'Text', 'TIFF': 'Tiff', 'UNKNOWN': 'Unknown', 'WEB_P': 'WebP', 'WORD_ML': 'WordML', 'XAML_FIXED': 'XamlFixed', 'XAML_FLOW': 'XamlFlow', 'XAML_FLOW_PACK': 'XamlFlowPack', 'XLSX': 'Xlsx', 'XPS': 'Xps'})
