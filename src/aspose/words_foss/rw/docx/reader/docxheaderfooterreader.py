from __future__ import annotations
from aspose.words_foss.rw.docx.reader.docxreaderfactory import story_reader
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.document.warningstrings import HeaderFooterPartMissing
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.nrxsectenum import xml_to_header_footer_type
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    HeaderFooter = _lazy_import(globals(), 'HeaderFooter', 'aspose.words_foss.model.sections.headerfooter', 'HeaderFooter')
    xml_to_header_footer_type = _lazy_import(globals(), 'xml_to_header_footer_type', 'aspose.words_foss.rw.nrx.nrxsectenum', 'xml_to_header_footer_type')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


def read(reader: NrxDocumentReaderBase) -> None:
    doc_reader = reader

    xml_reader = doc_reader.xml_reader

    is_header = xml_reader.local_name == "headerReference"

    # Read attributes.
    type = None
    id = None
    while xml_reader.move_to_next_attribute():
        local_name = xml_reader.local_name
        if local_name == "type":  # w:type
            type = xml_reader.value
        elif local_name == "id":  # r:id
            id = xml_reader.value
        # Otherwise: ignore.

    # Create the header object.
    header_footer_type = xml_to_header_footer_type(type, is_header)
    header_footer = HeaderFooter(doc_reader.document, header_footer_type)

    # Read the header part.
    part_reader = doc_reader.switch_to_part_reader_by_rel_id(id)
    if part_reader is not None:
        doc_reader.is_in_header_footer = True
        story_reader().read(doc_reader, header_footer)
        header_footer.is_linked_to_previous = False
        doc_reader.is_in_header_footer = False
        doc_reader.restore_part_reader()

        # WORDSNET-28848 Look for parent section ignoring current container node type.
        section = doc_reader.cur_container.get_ancestor(NodeType.Section)
        doc_reader.insert_header_footer(section, header_footer)
    else:
        doc_reader.warn(WarningType.UnexpectedContent, WarningSource.Docx, HeaderFooterPartMissing)