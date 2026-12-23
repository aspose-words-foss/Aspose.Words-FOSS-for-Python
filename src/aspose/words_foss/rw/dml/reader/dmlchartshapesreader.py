from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype import DmlChartUserShapeAnchorType
    from aspose.words_foss.rw.dml.reader.dmlcompositenodereader import DmlCompositeNodeReader
    from aspose.words_foss.rw.dml.reader.dmlpicturereader import DmlPictureReader
    from aspose.words_foss.rw.dml.reader.dmlshapereader import DmlShapeReader
    from dotnet.drawing import PointF
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlChartUserShapeAnchorType = _lazy_import(globals(), 'DmlChartUserShapeAnchorType', 'aspose.words_foss.model.drawing.charts.core.complextypes.dmlchartusershapeanchortype', 'DmlChartUserShapeAnchorType')
    DmlCompositeNodeReader = _lazy_import(globals(), 'DmlCompositeNodeReader', 'aspose.words_foss.rw.dml.reader.dmlcompositenodereader', 'DmlCompositeNodeReader')
    DmlPictureReader = _lazy_import(globals(), 'DmlPictureReader', 'aspose.words_foss.rw.dml.reader.dmlpicturereader', 'DmlPictureReader')
    DmlShapeReader = _lazy_import(globals(), 'DmlShapeReader', 'aspose.words_foss.rw.dml.reader.dmlshapereader', 'DmlShapeReader')
    PointF = _lazy_import(globals(), 'PointF', 'dotnet.drawing', 'PointF')


class DmlChartShapesReader(DmlReaderBase):
    def __init__(self, reader: DocxDocumentReaderBase) -> None:
        super().__init__()
        self.__document_reader: DocxDocumentReaderBase = reader

    @staticmethod
    def get_anchor_type(elementName: str) -> DmlChartUserShapeAnchorType:
        if elementName == "absSizeAnchor":
            return DmlChartUserShapeAnchorType.Absolute
        return DmlChartUserShapeAnchorType.Relative

    @overload
    @staticmethod
    def read(reader: DocxDocumentReaderBase, userShapesId: str, /) -> None: ...
    @overload
    @staticmethod
    def read(reader: DocxDocumentReaderBase, /) -> None: ...
    @staticmethod
    def read(reader: DocxDocumentReaderBase, userShapesId: str = ..., /) -> None:
        if userShapesId is ...:
            chart_shapes_reader = DmlChartShapesReader(reader)
            while reader.xml_reader.read_child("userShapes"):
                chart_shapes_reader.read_user_shape()
            return
        reader.switch_to_part_reader_by_rel_id(userShapesId)
        DmlChartShapesReader.read(reader)
        reader.restore_part_reader()

    def read_anchor_point(self) -> PointF:
        element_name = self.xml_reader.local_name

        # WORDSNET-15569 cx cy might be attributes.
        x = self.xml_reader.read_double_attribute("cx", 0)
        y = self.xml_reader.read_double_attribute("cy", 0)

        while self.xml_reader.read_child(element_name):
            local_name = self.xml_reader.local_name
            if local_name in ("x", "cx"):
                x = formatterpal.parse_double(self.xml_reader.read_string())
            elif local_name in ("y", "cy"):
                y = formatterpal.parse_double(self.xml_reader.read_string())
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        return PointF(x, y)

    def read_user_shape(self) -> None:
        element_name = self.xml_reader.local_name
        shape = None

        from_ = PointF.empty
        to = PointF.empty

        while self.xml_reader.read_child(element_name):
            local_name = self.xml_reader.local_name
            if local_name == "from":
                from_ = self.read_anchor_point()
            elif local_name in ("to", "ext"):
                to = self.read_anchor_point()
            elif local_name in ("cxnSp", "sp"):
                shape = DmlShapeReader.read(self.__document_reader)
            elif local_name == "grpSp":
                shape = DmlCompositeNodeReader.read_group(self.__document_reader)
            elif local_name == "pic":
                shape = DmlPictureReader.read(self.__document_reader)
            elif local_name == "graphicFrame":
                # Attempts to create document with graphic frame in user shapes
                # failed while resolving WORDSNET-14542, so currently skip this item.
                self.warn_not_supported_and_ignore_element(self.xml_reader)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

        if shape is not None:
            # WORDSNET-14006 Mimic MS Word behavior - remove empty group shape.
            if shape.is_group and not shape.has_child_nodes:
                shape.remove()
            else:
                shape.from_ = from_
                shape.to = to
                shape.anchor_type = DmlChartShapesReader.get_anchor_type(element_name)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__document_reader.xml_reader