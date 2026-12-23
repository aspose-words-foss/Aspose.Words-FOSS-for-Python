from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.reader.dmlchartreader import DmlChartReader
    from aspose.words_foss.rw.dml.reader.dmlcompositenodereader import DmlCompositeNodeReader
    from aspose.words_foss.rw.dml.reader.dmlcontentpartreader import DmlContentPartReader
    from aspose.words_foss.rw.dml.reader.dmldiagramreader import DmlDiagramReader
    from aspose.words_foss.rw.dml.reader.dmlpicturereader import DmlPictureReader
    from aspose.words_foss.rw.dml.reader.dmlshapereader import DmlShapeReader
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningstrings import UnexpectedTagOrAttribute
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    DmlChartReader = _lazy_import(globals(), 'DmlChartReader', 'aspose.words_foss.rw.dml.reader.dmlchartreader', 'DmlChartReader')
    DmlCompositeNodeReader = _lazy_import(globals(), 'DmlCompositeNodeReader', 'aspose.words_foss.rw.dml.reader.dmlcompositenodereader', 'DmlCompositeNodeReader')
    DmlContentPartReader = _lazy_import(globals(), 'DmlContentPartReader', 'aspose.words_foss.rw.dml.reader.dmlcontentpartreader', 'DmlContentPartReader')
    DmlDiagramReader = _lazy_import(globals(), 'DmlDiagramReader', 'aspose.words_foss.rw.dml.reader.dmldiagramreader', 'DmlDiagramReader')
    DmlPictureReader = _lazy_import(globals(), 'DmlPictureReader', 'aspose.words_foss.rw.dml.reader.dmlpicturereader', 'DmlPictureReader')
    DmlShapeReader = _lazy_import(globals(), 'DmlShapeReader', 'aspose.words_foss.rw.dml.reader.dmlshapereader', 'DmlShapeReader')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    UnexpectedTagOrAttribute = _lazy_import(globals(), 'UnexpectedTagOrAttribute', 'aspose.words_foss.model.document.warningstrings', 'UnexpectedTagOrAttribute')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class DmlGraphicsReader:
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def read(reader: DocxDocumentReaderBase) -> ShapeBase:
        graphics_reader = DmlGraphicsReader(reader)
        return graphics_reader.read_graphic()

    def read_alternate_content(self) -> Shape:
        shape = None
        while self.xml_reader.read_child("AlternateContent"):
            name = self.xml_reader.local_name
            if name == "Choice":
                shape = self.read_alternate_content_core()
            elif name == "Fallback":
                self.xml_reader.ignore_element()
            else:
                self.xml_reader.ignore_element()
        return shape

    def read_alternate_content_core(self) -> Shape:
        tag_name = self.xml_reader.local_name
        while self.xml_reader.read_child(tag_name):
            name = self.xml_reader.local_name
            if name == "contentPart":
                return DmlContentPartReader.read(self.__document_reader)
            self.xml_reader.ignore_element()
        return None

    def read_graphic(self) -> ShapeBase:
        # Has elements only.
        while self.xml_reader.read_child("graphic"):
            if self.xml_reader.local_name == "graphicData":
                return self.read_graphic_data()
            self.xml_reader.ignore_element()
        return None

    def read_graphic_data(self) -> ShapeBase:
        # Read attributes.
        while self.xml_reader.move_to_next_attribute():
            name = self.xml_reader.local_name
            if name == "uri":
                # This attribute tells the consumer how to interpret the graphicData.
                # Office supports a set of specific uri values:
                # http://schemas.openxmlformats.org/drawingml/2006/chart
                # http://schemas.openxmlformats.org/drawingml/2006/compatibility
                # http://schemas.openxmlformats.org/drawingml/2006/diagram
                # http://schemas.openxmlformats.org/drawingml/2006/lockedCanvas
                # http://schemas.openxmlformats.org/drawingml/2006/picture
                # http://schemas.openxmlformats.org/drawingml/2006/table
                # http://schemas.openxmlformats.org/drawingml/2006/ole
                # http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas
                # http://schemas.microsoft.com/office/word/2010/wordprocessingGroup
                # http://schemas.microsoft.com/office/word/2010/wordprocessingShape
                continue
            self.xml_reader.warn(
                WarningType.UnexpectedContent,
                WarningSource.DrawingML,
                UnexpectedTagOrAttribute.format(name),
            )

        # Read elements.
        # The spec says vaguely that any element from any namespace can occur here. We only support some of course.
        while self.xml_reader.read_child("graphicData"):
            name = self.xml_reader.local_name
            if name in ("lockedCanvas", "wpc"):
                # wpc seems to be analog of locked canvas in Word 2013, the only difference it is editable.
                return DmlCompositeNodeReader.read_locked_canvas(self.__document_reader)
            if name == "pic":
                return DmlPictureReader.read(self.__document_reader)
            if name == "chart":
                return DmlChartReader.read(self.__document_reader)
            if name == "relIds":
                return DmlDiagramReader.read(self.__document_reader)
            if name in ("wsp", "sp"):
                # ISO 29500 extension Wordprocessing shape.
                # I never saw sp as direct child of graphicData, but if wsp can be its child sp can too.
                return DmlShapeReader.read(self.__document_reader)
            if name in ("wgp", "grpSp"):
                # ISO 29500 extension Wordprocessing group shape.
                # I never saw grpSp as direct child of graphicData, but if wpg can be its child grpSp can too.
                return DmlCompositeNodeReader.read_group(self.__document_reader)
            if name == "contentPart":
                # ISO 29500 17.3.3.2 contentPart (Content Part)
                return DmlContentPartReader.read(self.__document_reader)
            if name == "AlternateContent":
                # WORDSNET-11918 Read Choose from this AlternateContent.
                return self.read_alternate_content()
            self.xml_reader.ignore_element()
        return None

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader