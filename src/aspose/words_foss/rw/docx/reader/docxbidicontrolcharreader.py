from __future__ import annotations
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.bidi import bidichars
    from aspose.foundation.bidi import bidicontrolcharutil
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.text.runpr import RunPr
else:
    bidichars = _lazy_import(globals(), 'bidichars', 'aspose.foundation.bidi', 'bidichars')
    bidicontrolcharutil = _lazy_import(globals(), 'bidicontrolcharutil', 'aspose.foundation.bidi', 'bidicontrolcharutil')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


def read(reader: NrxDocumentReaderBase, inlineReader: 'DocxInlineReader') -> None:
    from aspose.words_foss.rw.docx.reader.docxinlinereader import DocxInlineReader  # noqa: F401

    # Reader should be positioned on either 'dir' or 'bdo' element.
    xml_reader = reader.xml_reader
    bidi_control_char_type = xml_reader.local_name


    # Read text direction attribute.
    bidi_text_direction = xml_reader.read_attribute("ltr")
    bidi_char = bidicontrolcharutil.to_bidi_char(bidi_control_char_type, bidi_text_direction)

    # Add run with BiDi control character.
    run = Run(reader.document, bidi_char, RunPr())
    reader.add_child(run)

    # Read children elements.
    xml_reader.move_to_element()
    while xml_reader.read_child(bidi_control_char_type):
        inlineReader.read_child(reader)

    # Close 'bdo' or 'dir' element.
    run = Run(reader.document, bidichars.PDF, RunPr())
    reader.add_child(run)