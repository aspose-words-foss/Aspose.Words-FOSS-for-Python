from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.document.ooxmlcomplianceinfo import OoxmlComplianceInfo
    from aspose.words_foss.model.drawing.core.dml.path.dmlpath import DmlPath
    from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
    from aspose.words_foss.model.drawing.core.dml.fills.dmlpathfillmode import DmlPathFillMode
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.path.dmladjustablecoordinate import DmlAdjustableCoordinate
    from aspose.words_foss.model.drawing.core.dml.path.dmladjustableangle import DmlAdjustableAngle
    from aspose.words_foss.model.drawing.core.dml.path.dmlarcto import DmlArcTo
    from aspose.words_foss.model.drawing.core.dml.path.dmlclose import DmlClose
    from aspose.words_foss.model.drawing.core.dml.path.dmlcubicbezierto import DmlCubicBezierTo
    from aspose.words_foss.model.drawing.core.dml.dmlenum import dml_to_path_fill_mode
    from aspose.words_foss.model.drawing.core.dml.path.dmllineto import DmlLineTo
    from aspose.words_foss.model.drawing.core.dml.path.dmlmoveto import DmlMoveTo
    from aspose.words_foss.model.drawing.core.dml.path.dmlquadraticbezierto import DmlQuadraticBezierTo
else:
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NrxXmlReader = _lazy_import(globals(), 'NrxXmlReader', 'aspose.words_foss.model.nrx.nrxxmlreader', 'NrxXmlReader')
    DmlPath = _lazy_import(globals(), 'DmlPath', 'aspose.words_foss.model.drawing.core.dml.path.dmlpath', 'DmlPath')
    DmlAdjustablePoint = _lazy_import(globals(), 'DmlAdjustablePoint', 'aspose.words_foss.model.drawing.core.dml.dmladjustablepoint', 'DmlAdjustablePoint')
    DmlAdjustableCoordinate = _lazy_import(globals(), 'DmlAdjustableCoordinate', 'aspose.words_foss.model.drawing.core.dml.path.dmladjustablecoordinate', 'DmlAdjustableCoordinate')
    DmlAdjustableAngle = _lazy_import(globals(), 'DmlAdjustableAngle', 'aspose.words_foss.model.drawing.core.dml.path.dmladjustableangle', 'DmlAdjustableAngle')
    DmlArcTo = _lazy_import(globals(), 'DmlArcTo', 'aspose.words_foss.model.drawing.core.dml.path.dmlarcto', 'DmlArcTo')
    DmlClose = _lazy_import(globals(), 'DmlClose', 'aspose.words_foss.model.drawing.core.dml.path.dmlclose', 'DmlClose')
    DmlCubicBezierTo = _lazy_import(globals(), 'DmlCubicBezierTo', 'aspose.words_foss.model.drawing.core.dml.path.dmlcubicbezierto', 'DmlCubicBezierTo')
    dml_to_path_fill_mode = _lazy_import(globals(), 'dml_to_path_fill_mode', 'aspose.words_foss.model.drawing.core.dml.dmlenum', 'dml_to_path_fill_mode')
    DmlLineTo = _lazy_import(globals(), 'DmlLineTo', 'aspose.words_foss.model.drawing.core.dml.path.dmllineto', 'DmlLineTo')
    DmlMoveTo = _lazy_import(globals(), 'DmlMoveTo', 'aspose.words_foss.model.drawing.core.dml.path.dmlmoveto', 'DmlMoveTo')
    DmlQuadraticBezierTo = _lazy_import(globals(), 'DmlQuadraticBezierTo', 'aspose.words_foss.model.drawing.core.dml.path.dmlquadraticbezierto', 'DmlQuadraticBezierTo')


class DmlPathReader(DmlReaderBase):
    def __init__(self, reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> None:
        super().__init__()
        self.__reader: NrxXmlReader = reader
        self.__compliance_info: OoxmlComplianceInfo = complianceInfo
        self.__path: DmlPath = DmlPath()

    def check_for_iso_transitional(self, value: str) -> None:
        if (self.__compliance_info is not None) and NrxXmlReader.is_universal_measure(value):
            self.__compliance_info.mark_as_iso_transitional()

    @staticmethod
    def read(reader: NrxXmlReader, complianceInfo: OoxmlComplianceInfo) -> DmlPath:
        if reader.local_name != "path":
            return None

        path_reader = DmlPathReader(reader, complianceInfo)
        path_reader.read_path()
        return path_reader.__path

    def read_arc_to(self) -> IDmlPathPart:
        arc_to = DmlArcTo()
        h_r = self.__reader.read_attribute("hR", "")
        self.check_for_iso_transitional(h_r)
        arc_to.height_radius = DmlAdjustableCoordinate(h_r)
        w_r = self.__reader.read_attribute("wR", "")
        self.check_for_iso_transitional(w_r)
        arc_to.width_radius = DmlAdjustableCoordinate(w_r)
        arc_to.start_angle = DmlAdjustableAngle(self.__reader.read_attribute("stAng", ""))
        arc_to.swing_angle = DmlAdjustableAngle(self.__reader.read_attribute("swAng", ""))
        return arc_to

    @staticmethod
    def read_close() -> IDmlPathPart:
        return DmlClose()

    def read_cubic_bez_to(self) -> IDmlPathPart:
        points = [None] * 3
        index = 0
        while self.__reader.read_child("cubicBezTo"):
            name = self.__reader.local_name
            if name == "pt":
                if index < len(points):
                    points[index] = self.read_point()
                    index += 1
                else:
                    self.warn_unexpected_and_ignore_element(self.__reader)
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)

        return DmlCubicBezierTo(points)

    def read_fill_mode(self) -> DmlPathFillMode:
        value = self.__reader.read_attribute("fill", "")
        return dml_to_path_fill_mode(value)

    def read_line_to(self) -> IDmlPathPart:
        result = DmlLineTo()
        while self.__reader.read_child("lnTo"):
            name = self.__reader.local_name
            if name == "pt":
                result.point = self.read_point()
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)
        return result

    def read_move_to(self) -> IDmlPathPart:
        move_to = DmlMoveTo()
        while self.__reader.read_child("moveTo"):
            name = self.__reader.local_name
            if name == "pt":
                move_to.point = self.read_point()
                return move_to
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)
        return move_to

    def read_path(self) -> None:
        self.__path.fill_mode = self.read_fill_mode()

        while self.__reader.move_to_next_attribute():
            name = self.__reader.local_name
            if name == "h":
                self.__path.height = self.__reader.value_as_double
            elif name == "w":
                self.__path.width = self.__reader.value_as_double
            elif name == "stroke":
                self.__path.stroke = self.__reader.value_as_bool
            elif name == "extrusionOk":
                self.__path.extrusion_ok = self.__reader.value_as_bool
            else:
                self.warn_unexpected(self.__reader)

        while self.__reader.read_child("path"):
            name = self.__reader.local_name
            if name == "close":
                self.__path.add_path_part(self.read_close())
            elif name == "lnTo":
                self.__path.add_path_part(self.read_line_to())
            elif name == "moveTo":
                self.__path.add_path_part(self.read_move_to())
            elif name == "arcTo":
                self.__path.add_path_part(self.read_arc_to())
            elif name == "cubicBezTo":
                self.__path.add_path_part(self.read_cubic_bez_to())
            elif name == "quadBezTo":
                self.__path.add_path_part(self.read_quad_bez_to())
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)

    def read_point(self) -> DmlAdjustablePoint:
        if self.__reader.local_name != "pt":
            raise InvalidOperationException("Cannot read a point from the '{0}' tag. The 'pt' tag is required.")
        x = self.__reader.read_attribute("x", "")
        self.check_for_iso_transitional(x)
        y = self.__reader.read_attribute("y", "")
        self.check_for_iso_transitional(y)
        return DmlAdjustablePoint(x, y)

    def read_quad_bez_to(self) -> IDmlPathPart:
        points = [None] * 2
        index = 0
        while self.__reader.read_child("quadBezTo"):
            name = self.__reader.local_name
            if name == "pt":
                if index < len(points):
                    points[index] = self.read_point()
                    index += 1
                else:
                    self.warn_unexpected_and_ignore_element(self.__reader)
            else:
                self.warn_unexpected_and_ignore_element(self.__reader)

        return DmlQuadraticBezierTo(points)