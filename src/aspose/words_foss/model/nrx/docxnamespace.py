# generated from process group docxnamespace
from __future__ import annotations
from enum import IntEnum

class DocxNamespace(IntEnum):

    Relationships = 0
    Main = 1
    WmlBeta = 2
    SchemaLibrary = 3
    CustomXml = 4
    DrawingML = 5
    DrawingMLMain = 6
    DrawingMLPicture = 7
    DrawingMLDiagram = 8
    DrawingMLChart = 9
    DrawingMLLockedCanvas = 10
    ActiveX = 11
    DigitalSignature = 12
    MicrosoftDigitalSignature = 13
    MarkupCompatibility = 14
    WordprocessingCanvas = 15
    DrawingMLIso29500 = 16
    WordprocessingGroup = 17
    WordprocessingInk = 18
    WordrocessingShape = 19
    W14Markup = 20
    W15Markup = 21
    DrawingMLChartColorStyle = 22
    DrawingMLChartStyle = 23
    DrawingMLDiagram2008 = 24
    DrawingMLChart2007 = 25
    DrawingMLChartDrawing = 26
    Math = 27
    DrawingMLChartEx = 28
    DrawingMLChartEx1 = 29
    DrawingMLChartEx2 = 30
    DrawingMLChartEx3 = 31
    DrawingMLChartEx4 = 32
    DrawingMLChartEx5 = 33
    W16Symex = 34
    W16Cid = 35
    W16Markup = 36
    W16Cex = 37
    W16Sdtdh = 38
    Chart16Ac = 39
    CommentReaction = 40

    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, int):
            return None
        member = int.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
