from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.docxenum import docx_to_contact_identity_provider
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.personinternal import PersonInternal
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.document import warningstrings
else:
    docx_to_contact_identity_provider = _lazy_import(globals(), 'docx_to_contact_identity_provider', 'aspose.words_foss.model.nrx.docxenum', 'docx_to_contact_identity_provider')
    PersonInternal = _lazy_import(globals(), 'PersonInternal', 'aspose.words_foss.model.document.personinternal', 'PersonInternal')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')


def read(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.switch_to_part_reader_by_rel_type(reader.rel_types.people)
    if xml_reader is None:
        return

    reader.compliance_info.is_docx_extensions = True

    while xml_reader.read_child("people"):
        if xml_reader.local_name == "person":
            read_person(reader)
        else:
            warn_unexpected(xml_reader)
            xml_reader.ignore_element()

    reader.restore_part_reader()


def read_person(reader: DocxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader
    person = PersonInternal()

    # Read attributes.
    while xml_reader.move_to_next_attribute():
        if xml_reader.local_name == "author":
            person.author = xml_reader.value
        else:
            warn_unexpected(xml_reader)

    # Read elements.
    xml_reader.move_to_element()
    while xml_reader.read_child("person"):
        if xml_reader.local_name == "presenceInfo":
            read_presence_info(person, xml_reader)
        else:
            warn_unexpected(xml_reader)
            xml_reader.ignore_element()

    reader.document.people.add(person)


def read_presence_info(person: PersonInternal, xmlReader: NrxXmlReader) -> None:
    while xmlReader.move_to_next_attribute():
        if xmlReader.local_name == "providerId":
            person.identity_provider = docx_to_contact_identity_provider(xmlReader.value)
        elif xmlReader.local_name == "userId":
            person.user_id = xmlReader.value
        else:
            warn_unexpected(xmlReader)


def warn_unexpected(xmlReader: NrxXmlReader) -> None:
    xmlReader.warn(
        WarningType.UnexpectedContent,
        WarningSource.Docx,
        warningstrings.UnexpectedTagOrAttribute.format(xmlReader.local_name),
    )