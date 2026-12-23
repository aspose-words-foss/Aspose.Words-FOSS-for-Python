from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.text.run import Run
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import attrcollectionextension
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.rw.nrx.reader.nrxinlinereaderbase import NrxInlineReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr
else:
    attrcollectionextension = _lazy_import(globals(), 'attrcollectionextension', 'aspose.words_foss.model.formatting', 'attrcollectionextension')
    IInline = _lazy_import(globals(), 'IInline', 'aspose.words_foss.model.text.iinline', 'IInline')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase


class NrxFldSimpleReader:
    def __init__(self, inlineReader: NrxInlineReaderBase) -> None:
        self.__inline_reader: NrxInlineReaderBase = inlineReader

    def read(self, reader: 'NrxDocumentReaderBase', runPr: RunPr) -> None:
        from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
        from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart
        from aspose.words_foss.model.fields import fieldutil

        xml_reader = reader.xml_reader
        doc = reader.document

        field_code = xml_reader.read_attribute("instr", "")
        field_code_words = field_code.lstrip(' ').split(' ')
        field_type = fieldutil.get_field_type(field_code_words[0])
        field_start = FieldStart(doc, RunPr(), field_type)
        reader.add_child(field_start)
        reader.add_child(Run(doc, field_code))
        reader.add_child(FieldSeparator(doc, RunPr(), field_type))

        field_start.is_locked = NrxXmlReader.xml_to_bool(
            xml_reader.read_attribute("fldLock", "off"))

        self.__inline_reader.read_children(reader, runPr)

        # We need to set field end formatting to be the same as field value formatting
        # so that the merged data could be formatted correctly after merging.
        # (Currently, merged text takes formatting from merge field end).
        last_inline = reader.cur_container.last_child
        if not isinstance(last_inline, IInline):
            last_inline = None

        # WORDSNET-5397 andrnosk: Do not take formatting from lastInline if there is delete revision.
        if last_inline is not None and not last_inline.run_pr_i_inline.has_delete_revision:
            field_end_run_pr = attrcollectionextension.clone(last_inline.run_pr_i_inline)
        else:
            field_end_run_pr = RunPr()

        reader.add_child(FieldEnd(doc, field_end_run_pr, field_type, True))