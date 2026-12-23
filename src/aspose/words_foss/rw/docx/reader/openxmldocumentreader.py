from __future__ import annotations
import typing
from typing import TYPE_CHECKING

from aspose.words_foss.model.document.idocumentreader import IDocumentReader
if TYPE_CHECKING:
    from aspose.words_foss.model.document.fileformatinfo import FileFormatInfo

if TYPE_CHECKING:
    from aspose.words_foss.model.document.document import Document
    from aspose.words_foss.model.loading.loadoptions import LoadOptions


class OpenXmlDocumentReader(IDocumentReader):

    def __init__(self, stream: typing.IO[bytes], loadOptions: "LoadOptions", fileFormatInfo: FileFormatInfo, document: "Document") -> None:
        # alexnosk: Do not assert if fileFormatInfo is null, this means use specified LoadFormat explicitly without detection.
        # If code fails to read file it will fallback to file format detection.
        self.__load_options: "LoadOptions" = loadOptions
        self.__stream: typing.IO[bytes] = stream
        self.__file_format_info: FileFormatInfo = fileFormatInfo
        self.__document: "Document" = document

    def decrypt(self) -> typing.IO[bytes]:
        from aspose.words_foss.model.digitalsignatures import digitalsignatureutil
        return digitalsignatureutil.decrypt_file_system(self.__file_format_info.file_system, self.__load_options.password)

    @property
    def is_encrypted(self) -> bool:
        return self.__file_format_info is not None and self.__file_format_info.is_encrypted

    def read(self) -> None:
        from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
        from aspose.words_foss.rw.docx.reader.docxreader import DocxReader
        self.__document.compliance_info = OoxmlComplianceInfo()
        reader = DocxReader(self.__stream, self.__document, self.__load_options)
        reader.read()