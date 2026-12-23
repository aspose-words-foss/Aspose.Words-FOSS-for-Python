from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.nrx import docxdopenum
from aspose.words_foss.rw.nrx.reader import nrxframesetreader
from aspose.words_foss.model.styles import styleconvertutil
from aspose.words_foss.model.framesets.frameset import Frameset
from aspose.words_foss.model.framesets.framesetbordertype import FramesetBorderType
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_parts
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader import nrxsettingsreader
else:
    nrxsettingsreader = _lazy_import(globals(), 'nrxsettingsreader', 'aspose.words_foss.rw.nrx.reader', 'nrxsettingsreader')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase


def read(reader: DocxDocumentReaderBase) -> None:
    if _fast_paths.ENABLED:
        if _fast_parts.read_web_settings(reader) is not _fast_paths.DECLINED:
            return
    _read_web_settings_port(reader)

def _read_web_settings_port(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.web_settings)
    if xml_reader is None:
        return

    doc = reader.document
    doc_pr = doc.doc_pr

    while xml_reader.read_child("webSettings"):  # w:webSettings
        local_name = xml_reader.local_name
        if local_name == "frameset":
            frameset = Frameset()
            # Default value.
            frameset.frameset_border_type = FramesetBorderType.Raised
            doc.frameset = frameset
            nrxframesetreader.read(reader, frameset, True)
        elif local_name == "divs":
            nrxsettingsreader.read_divs(reader)
        elif local_name == "encoding":
            doc_pr.WebPageEncoding = xml_reader.read_val()
        elif local_name == "optimizeForBrowser":
            doc_pr.OptimizeForBrowser = xml_reader.read_bool_val()
            while xml_reader.move_to_next_attribute():
                if xml_reader.local_name == "target":  # iso29500 specific.
                    reader.compliance_info.mark_as_iso_transitional()
                    doc_pr.WebTarget = docxdopenum.docx_to_web_target(xml_reader.value)
        elif local_name == "relyOnVML":
            doc_pr.RelyOnVml = xml_reader.read_bool_val()
        elif local_name == "allowPNG":
            doc_pr.AllowPng = xml_reader.read_bool_val()
        elif local_name == "doNotRelyOnCSS":
            doc_pr.DoNotRelyOnCss = xml_reader.read_bool_val()
        elif local_name == "doNotSaveAsSingleFile":
            doc_pr.DoNotSaveWebPagesAsSingleFile = xml_reader.read_bool_val()
        elif local_name == "doNotOrganizeInFolder":
            doc_pr.DoNotOrganizeInFolder = xml_reader.read_bool_val()
        elif local_name == "doNotUseLongFileNames":
            doc_pr.DoNotUseLongFileNames = xml_reader.read_bool_val()
        elif local_name == "pixelsPerInch":
            doc_pr.PixelsPerInch = xml_reader.read_int_val()
        elif local_name == "targetScreenSz":
            doc_pr.TargetScreenSize = styleconvertutil.xml_to_screen_size(xml_reader.read_val())
        else:
            xml_reader.ignore_element()

    reader.restore_part_reader()
