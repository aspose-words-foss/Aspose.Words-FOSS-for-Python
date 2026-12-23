from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.rw.dml.reader.dmlcompositenodereader import DmlCompositeNodeReader
    from aspose.words_foss.model.drawing.groupshape import GroupShape
else:
    DmlCompositeNodeReader = _lazy_import(globals(), 'DmlCompositeNodeReader', 'aspose.words_foss.rw.dml.reader.dmlcompositenodereader', 'DmlCompositeNodeReader')


class DmlDiagramDrawingReader(DmlReaderBase):
    def __init__(self) -> None:
        super().__init__()

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> GroupShape:
        xml_reader = reader.xml_reader
        if xml_reader.local_name != "drawing":
            return None

        diagram_drawing = None
        while xml_reader.read_child("drawing"):
            if xml_reader.local_name == "spTree":
                diagram_drawing = DmlCompositeNodeReader.read_group(reader)
            else:
                DmlReaderBase.warn_not_supported_and_ignore_element(xml_reader)

        return diagram_drawing