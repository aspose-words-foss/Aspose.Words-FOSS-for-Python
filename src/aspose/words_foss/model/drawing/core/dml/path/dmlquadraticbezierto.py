from __future__ import annotations

import copy
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType
    from aspose.words_foss.rw.dml.writer.dmlwriterutil import write_dml_adjustable_point
else:
    DmlAdjustablePoint = _lazy_import(globals(), 'DmlAdjustablePoint', 'aspose.words_foss.model.drawing.core.dml.dmladjustablepoint', 'DmlAdjustablePoint')
    DmlPathPartType = _lazy_import(globals(), 'DmlPathPartType', 'aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype', 'DmlPathPartType')
    write_dml_adjustable_point = _lazy_import(globals(), 'write_dml_adjustable_point', 'aspose.words_foss.rw.dml.writer.dmlwriterutil', 'write_dml_adjustable_point')

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder


class DmlQuadraticBezierTo(IDmlPathPart):
    def __init__(self, pathPoints: list[DmlAdjustablePoint]) -> None:
        self.__control_point: DmlAdjustablePoint = None
        self.__end_point: DmlAdjustablePoint = None
        if len(pathPoints) > 0:
            self.control_point = (
                pathPoints[0] if pathPoints[0] is not None else DmlAdjustablePoint()
            )
        if len(pathPoints) > 1:
            self.end_point = (
                pathPoints[1] if pathPoints[1] is not None else DmlAdjustablePoint()
            )

    def clone(self) -> IDmlPathPart:
        lhs = copy.copy(self)
        if self.__control_point is not None:
            lhs.__control_point = self.__control_point.clone()
        if self.__end_point is not None:
            lhs.__end_point = self.__end_point.clone()
        return lhs

    @property
    def control_point(self) -> DmlAdjustablePoint:
        return self.__control_point

    @control_point.setter
    def control_point(self, value: DmlAdjustablePoint) -> None:
        self.__control_point = value

    @property
    def end_point(self) -> DmlAdjustablePoint:
        return self.__end_point

    @end_point.setter
    def end_point(self, value: DmlAdjustablePoint) -> None:
        self.__end_point = value

    @property
    def path_part_type(self) -> DmlPathPartType:
        return DmlPathPartType.QuadraticBezierTo

    def write(self, builder: NrxXmlBuilder) -> None:
        builder.start_element("a:quadBezTo")
        write_dml_adjustable_point(self.control_point, builder)
        write_dml_adjustable_point(self.end_point, builder)
        builder.end_element("a:quadBezTo")