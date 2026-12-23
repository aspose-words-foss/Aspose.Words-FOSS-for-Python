from __future__ import annotations
import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlwriterutil
    from aspose.words_foss.model.drawing.core.dml.dmladjustablepoint import DmlAdjustablePoint
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    dmlwriterutil = _lazy_import(globals(), 'dmlwriterutil', 'aspose.words_foss.rw.dml.writer', 'dmlwriterutil')
    DmlPathPartType = _lazy_import(globals(), 'DmlPathPartType', 'aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype', 'DmlPathPartType')


class DmlLineTo(IDmlPathPart):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, point: DmlAdjustablePoint, /) -> None: ...
    def __init__(self, point: DmlAdjustablePoint = ..., /) -> None:
        self.__point = None if point is ... else point

    def clone(self) -> IDmlPathPart:
        lhs = copy.copy(self)
        if self.__point is not None:
            lhs.__point = self.__point.clone()
        return lhs

    @property
    def path_part_type(self) -> DmlPathPartType:
        return DmlPathPartType.LineTo

    @property
    def point(self) -> DmlAdjustablePoint:
        return self.__point

    @point.setter
    def point(self, value: DmlAdjustablePoint) -> None:
        self.__point = value

    def write(self, builder: NrxXmlBuilder) -> None:
        builder.start_element("a:lnTo")
        dmlwriterutil.write_dml_adjustable_point(self.point, builder)
        builder.end_element("a:lnTo")