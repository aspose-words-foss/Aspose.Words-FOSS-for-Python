from __future__ import annotations
from aspose.words_foss.model.saving.saveoptions import SaveOptions
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from dotnet.encoding import Encoding
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.model.saving.txtexportheadersfootersmode import TxtExportHeadersFootersMode
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    TxtExportHeadersFootersMode = _lazy_import(globals(), 'TxtExportHeadersFootersMode', 'aspose.words_foss.model.saving.txtexportheadersfootersmode', 'TxtExportHeadersFootersMode')


class TxtSaveOptionsBase(SaveOptions):
    def __init__(self) -> None:
        super().__init__()
        self.__encoding: Encoding = Encoding.UTF8
        self.__paragraph_break: str = controlchar.CrLf
        self.__force_page_breaks: bool = False
        self.__export_headers_footers_mode: TxtExportHeadersFootersMode = TxtExportHeadersFootersMode.PrimaryOnly

    @property
    def encoding(self) -> Encoding:
        return self.__encoding

    @_api.convert('web_name', 'dotnet.encoding:Encoding.get_encoding')  # integrate_port public_api
    @encoding.setter
    def encoding(self, value: Encoding) -> None:
        if value is None:
            raise ArgumentNullException("value")
        self.__encoding = value

    @property
    def export_headers_footers_mode(self) -> TxtExportHeadersFootersMode:
        return self.__export_headers_footers_mode

    @export_headers_footers_mode.setter
    def export_headers_footers_mode(self, value: TxtExportHeadersFootersMode) -> None:
        self.__export_headers_footers_mode = value

    @property
    def force_page_breaks(self) -> bool:
        return self.__force_page_breaks

    @force_page_breaks.setter
    def force_page_breaks(self, value: bool) -> None:
        self.__force_page_breaks = value

    @property
    def paragraph_break(self) -> str:
        return self.__paragraph_break

    @paragraph_break.setter
    def paragraph_break(self, value: str) -> None:
        argumentutil.check_not_null(value, "ParagraphBreak")
        self.__paragraph_break = value
