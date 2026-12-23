from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import NotSupportedTag
    from aspose.words_foss.model.document.warningstrings import ShapeIgnored
    from aspose.words_foss.model.document.warningstrings import UnexpectedTagOrAttribute
    from aspose.words_foss.model.document.warningtype import WarningType
    from dotnet.exceptions import ArgumentException
else:
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    NotSupportedTag = _lazy_import(globals(), 'NotSupportedTag', 'aspose.words_foss.model.document.warningstrings', 'NotSupportedTag')
    ShapeIgnored = _lazy_import(globals(), 'ShapeIgnored', 'aspose.words_foss.model.document.warningstrings', 'ShapeIgnored')
    UnexpectedTagOrAttribute = _lazy_import(globals(), 'UnexpectedTagOrAttribute', 'aspose.words_foss.model.document.warningstrings', 'UnexpectedTagOrAttribute')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')


class DmlReaderBase:
    @staticmethod
    def get_shape_type(tagName: str) -> DmlNodeType:
        if tagName == "sp":
            return DmlNodeType.Shape
        if tagName == "wsp":
            return DmlNodeType.WordprocessingShape
        if tagName == "cxnSp":
            return DmlNodeType.ConnectorShape
        if tagName == "lockedCanvas":
            return DmlNodeType.LockedCanvas
        if tagName == "wpc":
            return DmlNodeType.WordprocessingCanvas
        if tagName == "grpSp":
            return DmlNodeType.GroupShape
        if tagName == "wgp":
            return DmlNodeType.WordprocessingGroupShape
        if tagName == "spTree":
            return DmlNodeType.SpTree
        if tagName == "chart":
            return DmlNodeType.Chart
        if tagName == "relIds":
            return DmlNodeType.Diagram
        if tagName == "pic":
            return DmlNodeType.Picture
        if tagName == "graphicFrame":
            return DmlNodeType.GraphicFrame
        raise ArgumentException("Unexpected tag name")

    @staticmethod
    def warn_not_supported(reader: NrxXmlReader) -> None:
        reader.warn(
            WarningType.DataLoss,
            WarningSource.DrawingML,
            NotSupportedTag.format(reader.local_name),
        )

    @staticmethod
    def warn_not_supported_and_ignore_element(reader: NrxXmlReader) -> None:
        DmlReaderBase.warn_not_supported(reader)
        reader.ignore_element()

    @staticmethod
    def warn_shape_ignored(reader: NrxXmlReader, details: str) -> None:
        reader.warn(
            WarningType.UnexpectedContent,
            WarningSource.DrawingML,
            ShapeIgnored.format(details),
        )

    @staticmethod
    def warn_unexpected(reader: NrxXmlReader) -> None:
        reader.warn(
            WarningType.UnexpectedContent,
            WarningSource.DrawingML,
            UnexpectedTagOrAttribute.format(reader.local_name),
        )

    @staticmethod
    def warn_unexpected_and_ignore_element(reader: NrxXmlReader) -> None:
        DmlReaderBase.warn_unexpected(reader)
        reader.ignore_element()