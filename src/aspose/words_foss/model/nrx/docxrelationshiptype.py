# generated from process group docxrelationshiptype
from __future__ import annotations
from enum import IntEnum

class DocxRelationshipType(IntEnum):

    OfficeDocument = 0
    CoreProperties = 1
    ExtendedProperties = 2
    CustomProperties = 3
    Thumbnail = 4
    FontTable = 5
    Styles = 6
    Numbering = 7
    Settings = 8
    WebSettings = 9
    Theme = 10
    ThemeOverride = 11
    Header = 12
    Footer = 13
    Comments = 14
    CommentsEx = 15
    CommentsIds = 16
    CommentsExtensible = 17
    Footnotes = 18
    Endnotes = 19
    GlossaryDocument = 20
    CustomXml = 21
    AlternativeFormatChunk = 22
    Chart = 23
    DiagramColors = 24
    DiagramData = 25
    DiagramLayout = 26
    DiagramStyle = 27
    PrinterSettings = 28
    SubDocument = 29
    Image = 30
    Video = 31
    OleObject = 32
    Control = 33
    Package = 34
    Hyperlink = 35
    AttachedTemplate = 36
    Vba = 37
    Customizations = 38
    ChartDrawing = 39
    DiagramDrawing = 40
    CustomXmlProperties = 41
    VbaData = 42
    VbaProjectSignature = 43
    AttachedToolbars = 44
    MailMergeDataSource = 45
    MailMergeHeaderSource = 46
    MailMergeRecipientData = 47
    Font = 48
    Frameset = 49
    ControlBinary = 50
    SaveThroughXslt = 51
    ChartStyle = 52
    ChartColorStyle = 53
    People = 54
    ChartEx = 55
    WebExtensionTaskPanes = 56
    WebExtension = 57

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
