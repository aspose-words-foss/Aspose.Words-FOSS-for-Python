from __future__ import annotations
import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType
    from aspose.words_foss.rw.dml.writer.dmlwriterutil import write_dml_adjustable_point
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    DmlPathPartType = _lazy_import(globals(), 'DmlPathPartType', 'aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype', 'DmlPathPartType')
    write_dml_adjustable_point = _lazy_import(globals(), 'write_dml_adjustable_point', 'aspose.words_foss.rw.dml.writer.dmlwriterutil', 'write_dml_adjustable_point')


class DmlMoveTo(IDmlPathPart):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, point: DmlAdjustablePoint, /) -> None: ...

    def __init__(self, point: DmlAdjustablePoint = ..., /) -> None:
        self.__point: DmlAdjustablePoint = None
        if point is not ...:
            self.__point = point

    def clone(self) -> IDmlPathPart:
        lhs = copy.copy(self)
        if self.__point is not None:
            lhs.__point = self.__point.clone()
        return lhs

    @property
    def path_part_type(self) -> DmlPathPartType:
        return DmlPathPartType.MoveTo

    @property
    def point(self) -> DmlAdjustablePoint:
        return self.__point

    @point.setter
    def point(self, value: DmlAdjustablePoint) -> None:
        self.__point = value

    def write(self, builder: NrxXmlBuilder) -> None:
        builder.start_element("a:moveTo")
        write_dml_adjustable_point(self.point, builder)
        builder.end_element("a:moveTo")