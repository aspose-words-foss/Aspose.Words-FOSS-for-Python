from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx.nrxxmlutil import try_hex_to_int
else:
    try_hex_to_int = _lazy_import(globals(), 'try_hex_to_int', 'aspose.words_foss.model.nrx.nrxxmlutil', 'try_hex_to_int')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase


def read(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.comments_ex)
    if xml_reader is None:
        return

    while xml_reader.read_child("commentsEx"):
        if xml_reader.local_name == "commentEx":
            para_id = try_hex_to_int(xml_reader.read_attribute("paraId", "00000000"))
            para_id_parent = try_hex_to_int(xml_reader.read_attribute("paraIdParent", "00000000"))
            done = xml_reader.read_attribute("done", "0") != "0"
            reader.map_para_id_and_parent_para_id(para_id, para_id_parent, done)
        else:
            xml_reader.ignore_element()

    reader.restore_part_reader()