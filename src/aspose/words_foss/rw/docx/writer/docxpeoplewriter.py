from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docxcontenttype
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.model.saving import ooxmlcompliancecore
else:
    docxcontenttype = _lazy_import(globals(), 'docxcontenttype', 'aspose.words_foss.model.nrx', 'docxcontenttype')
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    ooxmlcompliancecore = _lazy_import(globals(), 'ooxmlcompliancecore', 'aspose.words_foss.model.saving', 'ooxmlcompliancecore')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.writer.docxdocumentwriterbase import DocxDocumentWriterBase
    from aspose.words_foss.model.document.personinternal import PersonInternal


def write(writer: DocxDocumentWriterBase) -> None:
    doc = writer.document
    if doc.people.count == 0 or writer.compliance == ooxmlcompliancecore.OoxmlComplianceCore.Ecma376:
        return

    builder = writer.create_child_part_and_builder(
        "people.xml", docxcontenttype.People, writer.rel_types.people)
    writer.push_builder(builder)

    builder.start_document_with_standard_namespaces("w15:people")

    for person in doc.people:
        write_person(person, writer)

    builder.end_document()  # w15:people
    writer.pop_builder()


def write_person(person: PersonInternal, writer: DocxDocumentWriterBase) -> None:
    builder = writer.current_builder

    builder.start_element("w15:person")

    builder.write_attribute("w15:author", person.author)

    builder.start_element("w15:presenceInfo")

    builder.write_attribute(
        "w15:providerId",
        docxenum.contact_identity_provider_to_docx(person.identity_provider))

    # WORDSNET-16147 Always write userId, even it is empty. It is required in scheme
    # https://msdn.microsoft.com/en-us/library/documentformat.openxml.office2013.word.presenceinfo.aspx
    builder.write_attribute_string("w15:userId", person.user_id)

    builder.end_element()  # w15:presenceInfo

    builder.end_element()  # w15:person