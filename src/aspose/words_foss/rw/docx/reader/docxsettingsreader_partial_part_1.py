from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.nrx import docxenum
    from aspose.words_foss.rw.nrx import nrxsectenum
    from aspose.words_foss.model.formatting import sectattr
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.document import warningtype
else:
    docxenum = _lazy_import(globals(), 'docxenum', 'aspose.words_foss.model.nrx', 'docxenum')
    nrxsectenum = _lazy_import(globals(), 'nrxsectenum', 'aspose.words_foss.rw.nrx', 'nrxsectenum')
    sectattr = _lazy_import(globals(), 'sectattr', 'aspose.words_foss.model.formatting', 'sectattr')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningtype = _lazy_import(globals(), 'warningtype', 'aspose.words_foss.model.document', 'warningtype')


def read_footnote_pr(reader: "DocxDocumentReaderBase", elemName: str, attrs: AttrCollection) -> None:
    xml_reader = reader.xml_reader

    is_endnote = (elemName == "endnotePr")
    key_delta = sectattr.EndnoteKeyDelta if is_endnote else 0

    while xml_reader.read_child(elemName):
        local_name = xml_reader.local_name
        if local_name == "pos":
            if is_endnote:
                value = nrxsectenum.xml_to_endnote_position(xml_reader.read_val())
            else:
                value = nrxsectenum.xml_to_footnote_position(xml_reader.read_val())
            attrs.set_attr(sectattr.FootnoteLocation + key_delta, value)
        elif local_name == "numFmt":
            attrs.set_attr(
                sectattr.FootnoteNumberStyle + key_delta,
                docxenum.docx_to_number_style(xml_reader.read_val()),
            )
        elif local_name == "numStart":
            attrs.set_attr(sectattr.FootnoteStartNumber + key_delta, xml_reader.read_int_val())
        elif local_name == "numRestart":
            attrs.set_attr(
                sectattr.FootnoteNumberingRule + key_delta,
                nrxsectenum.xml_to_note_numbering_rule(xml_reader.read_val()),
            )
        elif local_name == "footnote" or local_name == "endnote":
            if local_name == "footnote":
                rel_type = reader.rel_types.footnotes
            else:
                rel_type = reader.rel_types.endnotes

            if reader.get_part_by_relationship_type(reader.document_part, rel_type) is None:
                reader.warn(
                    warningtype.WarningType.UnexpectedContent,
                    warningsource.WarningSource.Docx,
                    warningstrings.FootnotePartMissing,
                )

            xml_reader.ignore_element_no_warn()
        else:
            xml_reader.ignore_element()