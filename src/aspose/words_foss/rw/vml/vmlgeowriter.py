from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.rw.vml.vmlgeowriter_partial_part_1 import VmlGeoWriter_partial_part_1
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import calculatedparam
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.foundation.common import formatterpal
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.operation import Operation
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
    from aspose.words_foss.rw.vml.vmlbuilder import VmlBuilder
else:
    calculatedparam = _lazy_import(globals(), 'calculatedparam', 'aspose.words_foss.model.drawing.core', 'calculatedparam')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Operation = _lazy_import(globals(), 'Operation', 'aspose.words_foss.model.drawing.core.operation', 'Operation')
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')
    VmlBuilder = _lazy_import(globals(), 'VmlBuilder', 'aspose.words_foss.rw.vml.vmlbuilder', 'VmlBuilder')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.formula import Formula
    from aspose.words_foss.model.drawing.core.handle import Handle
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.core.pathinfo import PathInfo
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.core.pathrectangle import PathRectangle
    from aspose.words_foss.model.drawing.shapebase import ShapeBase


class VmlGeoWriter(VmlGeoWriter_partial_part_1):
    def __init__(self, shape: ShapeBase, builder: NrxXmlBuilder) -> None:
        self.__arrow_ok = False
        self.__fill_ok = True
        self.__stroke_ok = True
        self.__shadow_ok = True
        self.__extrusion_ok = True
        self.__gradient_shape_ok = False
        self.__textpath_ok = False
        self.__x_limo = 0
        self.__y_limo = 0
        self.__connect_type = None
        self.__textbox_rects = None
        self.__connect_locs = None
        self.__connect_angles = None
        self.__points = None
        self.__path_infos = None
        self.__geometry_adjust = [None] * 10
        self.__formulas = None
        self.__handles = None
        self.__builder = builder
        self.__vml_builder = VmlBuilder(builder)
        self.__shape = shape

    @staticmethod
    def build_eqn_string(*args: str) -> str:
        sb = StringBuilder(32)
        sb.append(args[0])
        for arg in args[1:]:
            sb.append(" ")
            sb.append(arg)
        return sb.to_string()

    @staticmethod
    def build_point(x: str, y: str) -> str:
        return f"{x},{y}"

    @staticmethod
    def get_formula_eqn(formula: Formula) -> str:
        if formula.Operation == Operation.Sum and formula.Param2 == 0 and formula.Param3 == 0:
            return VmlGeoWriter.build_eqn_string(
                "val",
                VmlGeoWriter.get_operand(formula.Param1, formula.is_param_1_calculated))

        operation = vmlenum.operation_to_vml(formula.Operation)

        if formula.Operation in (Operation.Abs, Operation.Sqrt):
            return VmlGeoWriter.build_eqn_string(
                operation,
                VmlGeoWriter.get_operand(formula.Param1, formula.is_param_1_calculated))

        if formula.Operation in (
            Operation.Mid,
            Operation.Min,
            Operation.Max,
            Operation.Atan2,
            Operation.Sin,
            Operation.Cos,
        ):
            return VmlGeoWriter.build_eqn_string(
                operation,
                VmlGeoWriter.get_operand(formula.Param1, formula.is_param_1_calculated),
                VmlGeoWriter.get_operand(formula.Param2, formula.is_param_2_calculated))

        return VmlGeoWriter.build_eqn_string(
            operation,
            VmlGeoWriter.get_operand(formula.Param1, formula.is_param_1_calculated),
            VmlGeoWriter.get_operand(formula.Param2, formula.is_param_2_calculated),
            VmlGeoWriter.get_operand(formula.Param3, formula.is_param_3_calculated))

    @staticmethod
    def get_handle_value(value: PathValue) -> str:
        if value.is_formula:
            if value.value == 0:
                return "topLeft"
            if value.value == 1:
                return "bottomRight"
            if value.value == 2:
                return "center"
            if value.value < 256:
                return "@" + str(value.value - 3)
            return "#" + str(value.value - 256)
        return str(value.value)

    @staticmethod
    def get_operand(value: int, isRef: bool) -> str:
        if isRef:
            names = {
                0x140: "xcenter",
                0x141: "ycenter",
                0x142: "width",
                0x143: "height",
                0x153: "xlimo",
                0x154: "ylimo",
                0x1FC: "lineDrawn",
                0x4F7: "pixelLineWidth",
                0x4F8: "pixelWidth",
                0x4F9: "pixelHeight",
                0x4FC: "emuWidth",
                0x4FD: "emuHeight",
                0x4FE: "emuWidth2",
                0x4FF: "emuHeight2",
            }
            name = names.get(value)
            if name is not None:
                return name
            if value >= calculatedparam.FormulaReferenceMin:
                return "@" + str(value - calculatedparam.FormulaReferenceMin)
            if calculatedparam.Adjust1 <= value <= calculatedparam.Adjust8:
                return "#" + str(value - calculatedparam.Adjust1)
            raise InvalidOperationException("Unrecognized operand value in the formula.")
        return formatterpal.int_to_xml(value)

    @staticmethod
    def path_value_to_vml(pathValue: PathValue) -> str:
        if pathValue.is_formula:
            return "@" + str(pathValue.value)
        return formatterpal.int_to_str_no_zero(pathValue.value)

    def write_formulas(self) -> None:
        if self.__formulas is not None:
            self.__builder.start_element("v:formulas")

            for f in self.__formulas:
                self.__builder.start_element("v:f")
                self.__builder.write_attribute_string(
                    "eqn", VmlGeoWriter.get_formula_eqn(f))
                self.__builder.end_element()

            self.__builder.end_element()

    def write_handle_point(self, attribName: str, x: PathValue, y: PathValue) -> None:
        self.__builder.write_attribute_string(
            attribName,
            VmlGeoWriter.build_point(
                VmlGeoWriter.get_handle_value(x),
                VmlGeoWriter.get_handle_value(y)))

    def write_handles(self) -> None:
        if self.__handles is not None and len(self.__handles) > 0:
            self.__builder.start_element("v:handles")

            for h in self.__handles:
                self.__builder.start_element("v:h")

                self.write_handle_point(
                    "position",
                    PathValue(h.PositionX.packed_value, True),
                    PathValue(h.PositionY.packed_value, True))

                if h.HasSwitch:
                    self.__builder.write_attribute_string("switch", "")

                if h.HasPolar:
                    self.write_handle_point("polar", h.PolarX, h.PolarY)

                if h.HasMap:
                    self.write_handle_point("map", h.PolarX, h.PolarY)

                if h.HasRadiusRange:
                    self.write_handle_point("radiusrange", h.XMin, h.XMax)

                if h.HasXYRange:
                    if not (h.XMin.value == -2147483648 and h.XMax.value == 2147483647):
                        self.write_handle_point("xrange", h.XMin, h.XMax)

                    if not (h.YMin.value == -2147483648 and h.YMax.value == 2147483647):
                        self.write_handle_point("yrange", h.YMin, h.YMax)

                self.__builder.end_element()

            self.__builder.end_element()

    def write_path_attribute(self) -> None:
        if self.__points is None or len(self.__points) == 0:
            return

        if self.__path_infos is None or len(self.__path_infos) == 0:
            return

        sb = StringBuilder()
        points_processed = 0

        for path_info in self.__path_infos:
            sb.append(vmlenum.path_type_to_vml(path_info.path_type))

            point_count = path_info.get_point_count()
            for _ in range(point_count):
                if points_processed >= len(self.__points):
                    raise InvalidOperationException("Not enough parameters in geometry path.")

                pp = self.__points[points_processed]
                sb.append(VmlGeoWriter.path_value_to_vml(pp.x))
                sb.append(",")
                sb.append(VmlGeoWriter.path_value_to_vml(pp.y))
                sb.append(",")

                points_processed += 1

            if point_count > 0:
                sb.remove(sb.length - 1, 1)

        self.__builder.write_attribute("path", sb.to_string())