from __future__ import annotations

import typing
from typing import overload

from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.document import warningsource
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.words_foss.model.document.iwarningcallback import IWarningCallback
    from aspose.words_foss.model.borders.linestyle import LineStyle
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.document.warningsource import WarningSource
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')


class DocxXmlReader(NrxXmlReader):
    @overload
    def __init__(self, part: OpcPackagePart, cInfo: OoxmlComplianceInfo, /) -> None: ...
    @overload
    def __init__(self, part: OpcPackagePart, warningCallback: IWarningCallback, warningSource: WarningSource, cInfo: OoxmlComplianceInfo, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], cInfo: OoxmlComplianceInfo, /) -> None: ...
    @overload
    def __init__(self, stream: typing.IO[bytes], warningCallback: IWarningCallback, cInfo: OoxmlComplianceInfo, /) -> None: ...
    @overload
    def __init__(self, part: OpcPackagePart, cInfo: OoxmlComplianceInfo, xml: str, namespaces: dict[str, str], /) -> None: ...
    def __init__(self, part: OpcPackagePart | typing.IO[bytes], cInfo: OoxmlComplianceInfo | IWarningCallback, warningSource: WarningSource | OoxmlComplianceInfo | str = ..., namespaces: OoxmlComplianceInfo | dict[str, str] = ..., /) -> None:
        if isinstance(warningSource, str):
            # (part, cInfo, xml, namespaces)
            super().__init__(warningSource, namespaces)
            self.initialize(part, cInfo)
        elif isinstance(part, OpcPackagePart):
            if namespaces is not ...:
                # (part, warningCallback, warningSource, cInfo)
                super().__init__(part.stream, cInfo, warningSource)
                self.initialize(part, namespaces)
            else:
                # (part, cInfo)
                super().__init__(part.stream, None, warningsource.WarningSource.Docx)
                self.initialize(part, cInfo)
        elif warningSource is ...:
            # (stream, cInfo)
            super().__init__(part, None, warningsource.WarningSource.Docx)
            self.initialize(None, cInfo)
        else:
            # (stream, warningCallback, cInfo)
            super().__init__(part, cInfo, warningsource.WarningSource.Docx)
            self.initialize(None, warningSource)

    @property
    def compliance_info(self) -> OoxmlComplianceInfo:
        return self.__compliance_info

    def initialize(self, part: OpcPackagePart, cInfo: OoxmlComplianceInfo) -> None:
        self.__part: OpcPackagePart = part
        self.__compliance_info: OoxmlComplianceInfo = cInfo

    @property
    def part(self) -> OpcPackagePart:
        return self.__part

    def read_line_style(self) -> LineStyle:
        return docxenum.docx_to_line_style(self.value)