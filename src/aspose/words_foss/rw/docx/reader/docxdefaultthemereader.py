from __future__ import annotations
import threading

from aspose.words_foss.rw.docx.reader.docxthemereader import DocxThemeReader
from aspose.words_foss.model.themes.idefaultthemeprovider import IDefaultThemeProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader import docxreaderfactory
    from aspose.words_foss import resourceutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.docx.reader.docxxmlreader import DocxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.themes.theme import Theme
else:
    docxreaderfactory = _lazy_import(globals(), 'docxreaderfactory', 'aspose.words_foss.rw.docx.reader', 'docxreaderfactory')
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    DocxXmlReader = _lazy_import(globals(), 'DocxXmlReader', 'aspose.words_foss.rw.docx.reader.docxxmlreader', 'DocxXmlReader')
    OoxmlComplianceInfo = _lazy_import(globals(), 'OoxmlComplianceInfo', 'aspose.words_foss.model.document.ooxmlcomplianceinfo', 'OoxmlComplianceInfo')


class DocxDefaultThemeReader(IDefaultThemeProvider):
    __default_theme: Theme = None
    __default_theme_lock_object: threading.RLock = threading.RLock()
    __resource_name: str = "Aspose.Words.Resources.theme1.xml"

    def get_default_theme(self) -> Theme:
        if DocxDefaultThemeReader.__default_theme is None:
            with DocxDefaultThemeReader.__default_theme_lock_object:
                if DocxDefaultThemeReader.__default_theme is None:
                    DocxDefaultThemeReader.__default_theme = DocxDefaultThemeReader.read_default_theme()
        return DocxDefaultThemeReader.__default_theme

    @staticmethod
    def get_docx_document_reader_stub() -> OpcPackagePart:
        document_part_stub = OpcPackagePart("document.xml", "test")
        document_part_stub.stream = MemoryStream()
        streamutil.write_ansi_string_to_stream("<document />", document_part_stub.stream)
        document_part_stub.stream.seek(0)
        return document_part_stub

    @staticmethod
    def read_default_theme() -> Theme:
        with resourceutil.fetch_resource_stream(DocxDefaultThemeReader.__resource_name) as stream:
            stream.seek(0)
            xml_reader = DocxXmlReader(stream, OoxmlComplianceInfo())
            reader = docxreaderfactory.create_document_reader(DocxDefaultThemeReader.get_docx_document_reader_stub())
            reader.push_part_reader(xml_reader)
            return DocxThemeReader.read_theme_xml(reader)