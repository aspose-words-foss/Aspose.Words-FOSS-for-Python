# generated from process group warningsource
from __future__ import annotations
from enum import IntEnum
from aspose.words_foss import _public_api as _api  # integrate_port public_api

class WarningSource(IntEnum):

    UNKNOWN = 0
    Unknown = UNKNOWN
    LAYOUT = 1
    Layout = LAYOUT
    DRAWING_ML = 2
    DrawingML = DRAWING_ML
    OFFICE_MATH = 3
    OfficeMath = OFFICE_MATH
    SHAPES = 4
    Shapes = SHAPES
    METAFILE = 5
    Metafile = METAFILE
    XPS = 6
    Xps = XPS
    PDF = 7
    Pdf = PDF
    IMAGE = 8
    Image = IMAGE
    DOCX = 9
    Docx = DOCX
    DOC = 10
    Doc = DOC
    TEXT = 11
    Text = TEXT
    RTF = 12
    Rtf = RTF
    WORD_ML = 13
    WordML = WORD_ML
    NRX = 14
    Nrx = NRX
    ODT = 15
    Odt = ODT
    HTML = 16
    Html = HTML
    VALIDATOR = 17
    Validator = VALIDATOR
    XAML = 18
    Xaml = XAML
    SVM = 19
    Svm = SVM
    MATH_ML = 20
    MathML = MATH_ML
    FONT = 21
    Font = FONT
    SVG = 22
    Svg = SVG
    MARKDOWN = 23
    Markdown = MARKDOWN
    CHM = 24
    Chm = CHM
    EPUB = 25
    Epub = EPUB
    XML = 26
    Xml = XML
    XLSX = 27
    Xlsx = XLSX
    DOCLING = 28
    Docling = DOCLING

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member


WarningSource.name = _api.names({'CHM': 'Chm', 'DOC': 'Doc', 'DOCLING': 'Docling', 'DOCX': 'Docx', 'DRAWING_ML': 'DrawingML', 'EPUB': 'Epub', 'FONT': 'Font', 'HTML': 'Html', 'IMAGE': 'Image', 'LAYOUT': 'Layout', 'MARKDOWN': 'Markdown', 'MATH_ML': 'MathML', 'METAFILE': 'Metafile', 'NRX': 'Nrx', 'ODT': 'Odt', 'OFFICE_MATH': 'OfficeMath', 'PDF': 'Pdf', 'RTF': 'Rtf', 'SHAPES': 'Shapes', 'SVG': 'Svg', 'SVM': 'Svm', 'TEXT': 'Text', 'UNKNOWN': 'Unknown', 'VALIDATOR': 'Validator', 'WORD_ML': 'WordML', 'XAML': 'Xaml', 'XLSX': 'Xlsx', 'XML': 'Xml', 'XPS': 'Xps'})
