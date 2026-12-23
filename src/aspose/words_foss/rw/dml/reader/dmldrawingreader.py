from __future__ import annotations
from aspose.words_foss.rw.dml.reader.dmldrawingreader_partial_part_1 import DmlDrawingReader_partial_part_1

from typing import TYPE_CHECKING

from aspose.foundation.base import debug

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.collections.auto.pointlist import PointList
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.rw.dml.reader import dmlbasicsreader
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.words_foss.model.drawing import horizontalalignment
    from aspose.words_foss.model.drawing import relativehorizontalposition
    from aspose.words_foss.model.drawing import relativeverticalposition
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import verticalalignment
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.document import warningtype
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    PointList = _lazy_import(globals(), 'PointList', 'aspose.foundation.collections.auto.pointlist', 'PointList')
    PathPoint = _lazy_import(globals(), 'PathPoint', 'aspose.words_foss.model.drawing.core.pathpoint', 'PathPoint')
    dmlbasicsreader = _lazy_import(globals(), 'dmlbasicsreader', 'aspose.words_foss.rw.dml.reader', 'dmlbasicsreader')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    horizontalalignment = _lazy_import(globals(), 'horizontalalignment', 'aspose.words_foss.model.drawing', 'horizontalalignment')
    relativehorizontalposition = _lazy_import(globals(), 'relativehorizontalposition', 'aspose.words_foss.model.drawing', 'relativehorizontalposition')
    relativeverticalposition = _lazy_import(globals(), 'relativeverticalposition', 'aspose.words_foss.model.drawing', 'relativeverticalposition')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    verticalalignment = _lazy_import(globals(), 'verticalalignment', 'aspose.words_foss.model.drawing', 'verticalalignment')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    warningtype = _lazy_import(globals(), 'warningtype', 'aspose.words_foss.model.document', 'warningtype')

if TYPE_CHECKING:
    from aspose.words_foss.rw.docx.reader.docxdocumentreaderbase import DocxDocumentReaderBase
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr


class DmlDrawingReader(DmlDrawingReader_partial_part_1):
    def __init__(self) -> None:
        self.__reader: DocxDocumentReaderBase = None
        self.__xml_reader: NrxXmlReader = None
        self.__shape_pr: ShapePr = None
        self.__drawing_ml: ShapeBase = None
        self.__doc_pr_extensions: StringToObjDictionary[DmlExtension] = None

    def read_percentage_as_vml(self) -> int:
        as_fraction = dmlpercentageutil.from_percent_or_dml_percent(
            self.__xml_reader.read_string(), self.__reader.compliance_info)
        return dmlpercentageutil.dml_to_vml_percent(
            dmlpercentageutil.to_dml_percent(as_fraction))

    def read_position_h(self) -> None:
        # Read attributes.
        while self.__xml_reader.move_to_next_attribute():
            name = self.__xml_reader.local_name
            if name == "relativeFrom":
                self.__shape_pr.set_attr(
                    shapeattr.RelativeHorizontalPosition,
                    dmlenum.dml_to_relative_horizontal_position(self.__xml_reader.value))
            else:
                self.__xml_reader.warn(
                    warningtype.WarningType.UnexpectedContent,
                    warningsource.WarningSource.DrawingML,
                    warningstrings.UnexpectedTagOrAttribute.format(name))

        # Read elements.
        while self.__xml_reader.read_child("positionH"):
            name = self.__xml_reader.local_name
            if name == "align":
                self.__shape_pr.set_attr(
                    shapeattr.HorizontalAlignment,
                    dmlenum.dml_to_horizontal_alignment(self.__xml_reader.read_string()))
            elif name == "posOffset":
                self.__shape_pr.set_attr(
                    shapeattr.Left,
                    convertutilcore.emu_to_point(self.__xml_reader.read_string_as_int()))
            # MSWord 2010 An ST_Percentage element that specifies the horizontal offset.
            elif name == "pctPosHOffset":
                self.__shape_pr.set_attr(
                    shapeattr.LeftPercent,
                    self.read_percentage_as_vml())
            else:
                self.__xml_reader.ignore_element()

    def read_position_v(self) -> None:
        # Read attributes.
        while self.__xml_reader.move_to_next_attribute():
            name = self.__xml_reader.local_name
            if name == "relativeFrom":
                self.__shape_pr.set_attr(
                    shapeattr.RelativeVerticalPosition,
                    dmlenum.dml_to_relative_vertical_position(self.__xml_reader.value))
            else:
                self.__xml_reader.warn(
                    warningtype.WarningType.UnexpectedContent,
                    warningsource.WarningSource.DrawingML,
                    warningstrings.UnexpectedTagOrAttribute.format(name))

        # Read elements.
        while self.__xml_reader.read_child("positionV"):
            name = self.__xml_reader.local_name
            if name == "align":
                self.__shape_pr.set_attr(
                    shapeattr.VerticalAlignment,
                    dmlenum.dml_to_vertical_alignment(self.__xml_reader.read_string()))
            elif name == "posOffset":
                self.__shape_pr.set_attr(
                    shapeattr.Top,
                    convertutilcore.emu_to_point(self.__xml_reader.read_string_as_int()))
            # MSWord 2010 An ST_Percentage element as specified in [ISO/IEC29500-4:2011] section 12.1.2.2 and
            # [ISO/IEC29500-1:2011] section 20.1.10.40 that specifies the vertical offset.
            elif name == "pctPosVOffset":
                self.__shape_pr.set_attr(
                    shapeattr.TopPercent,
                    self.read_percentage_as_vml())
            else:
                self.__xml_reader.ignore_element()

    def read_simple_pos(self) -> None:
        self.__shape_pr.set_attr(
            shapeattr.RelativeHorizontalPosition,
            relativehorizontalposition.RelativeHorizontalPosition.Page)
        self.__shape_pr.set_attr(
            shapeattr.HorizontalAlignment,
            horizontalalignment.HorizontalAlignment.None_)

        self.__shape_pr.set_attr(
            shapeattr.RelativeVerticalPosition,
            relativeverticalposition.RelativeVerticalPosition.Page)
        self.__shape_pr.set_attr(
            shapeattr.VerticalAlignment,
            verticalalignment.VerticalAlignment.None_)

        pos = dmlbasicsreader.read_xy(self.__xml_reader, self.__reader.compliance_info)
        self.__shape_pr.set_attr(shapeattr.Left, convertutilcore.emu_to_point(pos.x))
        self.__shape_pr.set_attr(shapeattr.Top, convertutilcore.emu_to_point(pos.y))

    def read_size_rel_h(self) -> None:
        while self.__xml_reader.move_to_next_attribute():
            name = self.__xml_reader.local_name
            if name == "relativeFrom":
                self.__shape_pr.set_attr(
                    shapeattr.RelativeWidth,
                    dmlenum.dml_to_relative_width(self.__xml_reader.value))
            else:
                self.__xml_reader.warn(
                    warningtype.WarningType.UnexpectedContent,
                    warningsource.WarningSource.DrawingML,
                    warningstrings.UnexpectedTagOrAttribute.format(name))

        # Read elements.
        while self.__xml_reader.read_child("sizeRelH"):
            name = self.__xml_reader.local_name
            if name == "pctWidth":
                self.__shape_pr.set_attr(
                    shapeattr.WidthPercent,
                    self.read_percentage_as_vml())
            else:
                self.__xml_reader.ignore_element()

    def read_size_rel_v(self) -> None:
        while self.__xml_reader.move_to_next_attribute():
            name = self.__xml_reader.local_name
            if name == "relativeFrom":
                self.__shape_pr.set_attr(
                    shapeattr.RelativeHeight,
                    dmlenum.dml_to_relative_height(self.__xml_reader.value))
            else:
                self.__xml_reader.warn(
                    warningtype.WarningType.UnexpectedContent,
                    warningsource.WarningSource.DrawingML,
                    warningstrings.UnexpectedTagOrAttribute.format(name))

        # Read elements.
        while self.__xml_reader.read_child("sizeRelV"):
            name = self.__xml_reader.local_name
            if name == "pctHeight":
                self.__shape_pr.set_attr(
                    shapeattr.HeightPercent,
                    self.read_percentage_as_vml())
            else:
                self.__xml_reader.ignore_element()

    def read_wrap_polygon(self) -> None:
        points = PointList()

        # Has elements only.
        while self.__xml_reader.read_child("wrapPolygon"):
            name = self.__xml_reader.local_name
            if name in ("start", "lineTo"):
                points.add(dmlbasicsreader.read_xy(self.__xml_reader, self.__reader.compliance_info))
            else:
                self.__xml_reader.ignore_element()

        # OOXML might have last segment that runs back to the start point, we don't want it in the model.
        first = points[0]
        last = points[points.count - 1]
        if first == last:
            points.remove_at(points.count - 1)

        # Convert to path point objects.
        wrap_polygon = [None] * points.count
        for i in range(points.count):
            wrap_polygon[i] = PathPoint(points[i])

        self.__shape_pr.set_attr(shapeattr.WrapPolygonVertices, wrap_polygon)