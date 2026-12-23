from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.nrx.nrxxmlutil import try_hex_to_int
else:
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    try_hex_to_int = _lazy_import(globals(), 'try_hex_to_int', 'aspose.words_foss.model.nrx.nrxxmlutil', 'try_hex_to_int')


def read(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.comments_ids)
    if xml_reader is None:
        return

    reader.compliance_info.mark_as_has_docx_extensions_of(MsWordVersionCore.Word2016)

    while xml_reader.read_child("commentsIds"):
        if xml_reader.local_name == "commentId":
            para_id = try_hex_to_int(xml_reader.read_attribute("paraId", "0"))
            durable_id = try_hex_to_int(xml_reader.read_attribute("durableId", "0"))
            reader.map_para_id_and_durable_id(para_id, durable_id)
        else:
            xml_reader.ignore_element()

    reader.restore_part_reader()