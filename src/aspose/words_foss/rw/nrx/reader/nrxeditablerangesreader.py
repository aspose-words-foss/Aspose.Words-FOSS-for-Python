from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.editableranges.editablerangeend import EditableRangeEnd
    from aspose.words_foss.model.editableranges.editablerangestart import EditableRangeStart
    from aspose.words_foss.rw.nrx.reader.nrxannotation import NrxAnnotation
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
else:
    EditableRangeEnd = _lazy_import(globals(), 'EditableRangeEnd', 'aspose.words_foss.model.editableranges.editablerangeend', 'EditableRangeEnd')
    EditableRangeStart = _lazy_import(globals(), 'EditableRangeStart', 'aspose.words_foss.model.editableranges.editablerangestart', 'EditableRangeStart')
    NrxAnnotation = _lazy_import(globals(), 'NrxAnnotation', 'aspose.words_foss.rw.nrx.reader.nrxannotation', 'NrxAnnotation')


def read_editable_range_end(reader: NrxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader

    annotation = NrxAnnotation(xml_reader)
    if not annotation.has_id:
        return

    editable_range_end = EditableRangeEnd(reader.document, annotation.id)
    editable_range_end.displaced_by = annotation.displaced_by

    reader.add_cross_structure_annotation(editable_range_end)


def read_editable_range_start(reader: NrxDocumentReaderBase) -> None:
    xml_reader = reader.xml_reader

    annotation = NrxAnnotation(xml_reader)
    if not annotation.has_id:
        return

    editable_range_start = EditableRangeStart(
        reader.document, annotation.id, annotation.single_user, annotation.editor_group)
    editable_range_start.displaced_by = annotation.displaced_by

    if annotation.col_first >= 0 and annotation.col_last >= 0:
        editable_range_start.first_column = annotation.col_first
        editable_range_start.last_column = annotation.col_last

    reader.add_cross_structure_annotation(editable_range_start)