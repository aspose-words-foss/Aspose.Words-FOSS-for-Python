from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.warnings.warningsourcecore import WarningSourceCore
    from aspose.foundation.warnings.warningtypecore import WarningTypeCore
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    WarningSourceCore = _lazy_import(globals(), 'WarningSourceCore', 'aspose.foundation.warnings.warningsourcecore', 'WarningSourceCore')
    WarningTypeCore = _lazy_import(globals(), 'WarningTypeCore', 'aspose.foundation.warnings.warningtypecore', 'WarningTypeCore')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class WarningInfo:
    def __init__(self, warningType: WarningType, source: WarningSource, description: str) -> None:
        self.__warning_type: WarningType = warningType
        self.__source: WarningSource = source
        self.__description: str = description

    @staticmethod
    def convert_warning_source_core_to_warning_source(warningSourceCore: WarningSourceCore) -> WarningSource:
        mapping = {
            WarningSourceCore.Shapes: WarningSource.Shapes,
            WarningSourceCore.DrawingML: WarningSource.DrawingML,
            WarningSourceCore.Metafile: WarningSource.Metafile,
            WarningSourceCore.Xps: WarningSource.Xps,
            WarningSourceCore.Pdf: WarningSource.Pdf,
            WarningSourceCore.Image: WarningSource.Image,
            WarningSourceCore.Svm: WarningSource.Svm,
            WarningSourceCore.Font: WarningSource.Font,
        }
        return mapping.get(warningSourceCore, WarningSource.Unknown)

    @staticmethod
    def convert_warning_type_core_to_warning_type(warningTypeCore: WarningTypeCore) -> WarningType:
        mapping = {
            WarningTypeCore.DataLoss: WarningType.DataLoss,
            WarningTypeCore.MajorFormattingLoss: WarningType.MajorFormattingLoss,
            WarningTypeCore.MinorFormattingLoss: WarningType.MinorFormattingLoss,
            WarningTypeCore.FontSubstitution: WarningType.FontSubstitution,
            WarningTypeCore.UnexpectedContent: WarningType.UnexpectedContent,
        }
        return mapping.get(warningTypeCore, WarningType.MinorFormattingLoss)

    @property
    def description(self) -> str:
        return self.__description

    @property
    def source(self) -> WarningSource:
        return self.__source

    def to_string(self) -> str:
        description = '' if self.__description is None else self.__description
        return f"{self.__warning_type.name}, {self.__source.name}, {description}"

    def __str__(self) -> str:
        return self.to_string()

    @staticmethod
    def warning_source_to_string(warningSource: WarningSource) -> str:
        names = {
            WarningSource.Unknown: "Unknown",
            WarningSource.Layout: "Layout",
            WarningSource.DrawingML: "DrawingML",
            WarningSource.OfficeMath: "OfficeMath",
            WarningSource.Shapes: "Shapes",
            WarningSource.Metafile: "Metafile",
            WarningSource.Xps: "Xps",
            WarningSource.Pdf: "Pdf",
            WarningSource.Image: "Image",
            WarningSource.Docx: "Docx",
            WarningSource.Doc: "Doc",
            WarningSource.Text: "Text",
            WarningSource.Rtf: "Rtf",
            WarningSource.WordML: "WordML",
            WarningSource.Nrx: "Nrx",
            WarningSource.Odt: "Odt",
            WarningSource.Html: "Html",
            WarningSource.Svm: "Svm",
            WarningSource.Font: "Font",
            WarningSource.Svg: "Svg",
        }
        if warningSource in names:
            return names[warningSource]
        raise ArgumentOutOfRangeException("warningSource")

    @property
    def warning_type(self) -> WarningType:
        return self.__warning_type


from inspect import getattr_static as _static

WarningInfo.__init__ = _api.keywords(_static(WarningInfo, '__init__'), False, [['warningType', 'source', 'description']])
