from __future__ import annotations
import copy

from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType
    from aspose.words_foss.rw.dml.writer.dmlwriterutil import write_dml_adjustable_point
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    DmlAdjustablePoint = _lazy_import(globals(), 'DmlAdjustablePoint', 'aspose.words_foss.model.drawing.core.dml.dmladjustablepoint', 'DmlAdjustablePoint')
    DmlPathPartType = _lazy_import(globals(), 'DmlPathPartType', 'aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype', 'DmlPathPartType')
    write_dml_adjustable_point = _lazy_import(globals(), 'write_dml_adjustable_point', 'aspose.words_foss.rw.dml.writer.dmlwriterutil', 'write_dml_adjustable_point')


class DmlCubicBezierTo(IDmlPathPart):
    def __init__(self, pathPoints: list[DmlAdjustablePoint]) -> None:
        self.__control_point_1: DmlAdjustablePoint = None
        self.__control_point_2: DmlAdjustablePoint = None
        self.__end_point: DmlAdjustablePoint = None
        if len(pathPoints) > 0:
            self.control_point_1 = pathPoints[0] if pathPoints[0] is not None else DmlAdjustablePoint()
        if len(pathPoints) > 1:
            self.control_point_2 = pathPoints[1] if pathPoints[1] is not None else DmlAdjustablePoint()
        if len(pathPoints) > 2:
            self.end_point = pathPoints[2] if pathPoints[2] is not None else DmlAdjustablePoint()

    def clone(self) -> IDmlPathPart:
        lhs: DmlCubicBezierTo = copy.copy(self)

        if self.__control_point_1 is not None:
            lhs.__control_point_1 = self.__control_point_1.clone()

        if self.__control_point_2 is not None:
            lhs.__control_point_2 = self.__control_point_2.clone()

        if self.__end_point is not None:
            lhs.__end_point = self.__end_point.clone()

        return lhs

    @property
    def control_point_1(self) -> DmlAdjustablePoint:
        return self.__control_point_1

    @control_point_1.setter
    def control_point_1(self, value: DmlAdjustablePoint) -> None:
        self.__control_point_1 = value

    @property
    def control_point_2(self) -> DmlAdjustablePoint:
        return self.__control_point_2

    @control_point_2.setter
    def control_point_2(self, value: DmlAdjustablePoint) -> None:
        self.__control_point_2 = value

    @property
    def end_point(self) -> DmlAdjustablePoint:
        return self.__end_point

    @end_point.setter
    def end_point(self, value: DmlAdjustablePoint) -> None:
        self.__end_point = value

    @property
    def path_part_type(self) -> DmlPathPartType:
        return DmlPathPartType.CubicBezierTo

    def write(self, builder: NrxXmlBuilder) -> None:
        builder.start_element("a:cubicBezTo")
        write_dml_adjustable_point(self.control_point_1, builder)
        write_dml_adjustable_point(self.control_point_2, builder)
        write_dml_adjustable_point(self.end_point, builder)
        builder.end_element("a:cubicBezTo")