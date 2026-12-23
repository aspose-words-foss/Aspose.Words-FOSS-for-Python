# generated from process group fileformat
from __future__ import annotations
from enum import IntEnum

class FileFormat(IntEnum):

    Unknown = 0
    Xml = 1
    Emf = 2
    Wmf = 3
    Pict = 4
    Jpeg = 5
    Png = 6
    Bmp = 7
    Tiff = 8
    Gif = 9
    Eps = 10
    WebP = 11
    DocPreWord97 = 12
    Doc = 13
    Dot = 14
    Docx = 15
    Docm = 16
    Dotx = 17
    Dotm = 18
    WordML = 19
    FlatOpc = 20
    FlatOpcMacroEnabled = 21
    FlatOpcTemplate = 22
    FlatOpcTemplateMacroEnabled = 23
    Odt = 24
    Ott = 25
    Rtf = 26
    Html = 27
    HtmlFixed = 28
    Mhtml = 29
    Mobi = 30
    Chm = 31
    Epub = 32
    Azw3 = 33
    Txt = 34
    Markdown = 35
    Pdf = 36
    Xps = 37
    OpenXps = 38
    Svg = 39
    XamlFixed = 40
    XamlFlow = 41
    XamlFlowPack = 42
    Ps = 43
    Pcl = 44
    Mov = 45
    Ico = 46
    Odttf = 47
    Xlsx = 48
    MsWorks = 49
    Docling = 50

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
