from __future__ import annotations
import copy
import math

from aspose.words_foss.model.drawing.core.dml.path.idmlpathpart import IDmlPathPart
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.path.dmladjustableangle import DmlAdjustableAngle
    from aspose.words_foss.model.drawing.core.dml.path.dmladjustablecoordinate import DmlAdjustableCoordinate
    from aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype import DmlPathPartType
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    DmlPathPartType = _lazy_import(globals(), 'DmlPathPartType', 'aspose.words_foss.model.drawing.core.dml.path.dmlpathparttype', 'DmlPathPartType')


class DmlArcTo(IDmlPathPart):
    def __init__(self) -> None:
        self.__height_radius: DmlAdjustableCoordinate = None
        self.__start_angle: DmlAdjustableAngle = None
        self.__swing_angle: DmlAdjustableAngle = None
        self.__width_radius: DmlAdjustableCoordinate = None

    def clone(self) -> IDmlPathPart:
        lhs = copy.copy(self)

        if self.__height_radius is not None:
            lhs.__height_radius = self.__height_radius.clone()

        if self.__width_radius is not None:
            lhs.__width_radius = self.__width_radius.clone()

        # Cloning the DmlAdjustableAngle fields is skipped since they are immutable.

        return lhs

    @staticmethod
    def get_parametric_angle(noScaledWidthRadius: float, noScaledHeightRadius: float, angle: float) -> float:
        return math.atan2(
            (1.0 if noScaledHeightRadius < 1 else 1.0 / noScaledHeightRadius) * math.sin(angle),
            (1.0 if noScaledWidthRadius < 1 else 1.0 / noScaledWidthRadius) * math.cos(angle))

    @property
    def height_radius(self) -> DmlAdjustableCoordinate:
        return self.__height_radius

    @height_radius.setter
    def height_radius(self, value: DmlAdjustableCoordinate) -> None:
        self.__height_radius = value

    @property
    def path_part_type(self) -> DmlPathPartType:
        return DmlPathPartType.ArcTo

    @property
    def start_angle(self) -> DmlAdjustableAngle:
        return self.__start_angle

    @start_angle.setter
    def start_angle(self, value: DmlAdjustableAngle) -> None:
        self.__start_angle = value

    @property
    def swing_angle(self) -> DmlAdjustableAngle:
        return self.__swing_angle

    @swing_angle.setter
    def swing_angle(self, value: DmlAdjustableAngle) -> None:
        self.__swing_angle = value

    @property
    def width_radius(self) -> DmlAdjustableCoordinate:
        return self.__width_radius

    @width_radius.setter
    def width_radius(self, value: DmlAdjustableCoordinate) -> None:
        self.__width_radius = value

    def write(self, builder: NrxXmlBuilder) -> None:
        builder.write_element_with_attributes(
            "a:arcTo",
            "hR", self.height_radius.string,
            "wR", self.width_radius.string,
            "stAng", self.start_angle.string,
            "swAng", self.swing_angle.string)