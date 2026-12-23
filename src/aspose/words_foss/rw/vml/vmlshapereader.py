from __future__ import annotations

import base64
import re

from aspose.words_foss.model.styles import styleconvertutil


from dotnet.exceptions import FormatException

from aspose.words_foss.model.borders.border import Border
from aspose.words_foss.rw.nrx.reader.inrxvmlreader import INrxVmlReader
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss.rw.vml.vmlshapereaderbase import VmlShapeReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import imagedatautil
    from aspose.words_foss.model.nrx import nrxxmlutil
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapetypelibrary
    from aspose.words_foss.rw.vml import vmlcolor as vmlcolor_mod
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlolereader
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.words_foss.model.document import warningstrings
    from aspose.words_foss.model.nrx import zorderutil
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from dotnet.drawing import Point
    from dotnet.drawing import Size
    from dotnet.encoding import Encoding
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.diagramnodekind import DiagramNodeKind
    from aspose.words_foss.model.drawing.core.diagramnodelayout import DiagramNodeLayout
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.core.formula import Formula
    from aspose.words_foss.model.drawing.groupshape import GroupShape
    from aspose.words_foss.model.drawing.core.handle import Handle
    from aspose.words_foss.model.drawing.core.handlepoint import HandlePoint
    from aspose.words_foss.model.drawing.core.handlepositiontype import HandlePositionType
    from aspose.words_foss.model.drawing.core.handlepositionvalue import HandlePositionValue
    from aspose.words_foss.model.drawing.core.imagedatacore import ImageDataCore
    from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.core.pathinfo import PathInfo
    from aspose.words_foss.model.drawing.core.pathpoint import PathPoint
    from aspose.words_foss.model.drawing.core.pathrectangle import PathRectangle
    from aspose.words_foss.model.drawing.core.pathtype import PathType
    from aspose.words_foss.model.drawing.core.pathvalue import PathValue
    from aspose.words_foss.model.drawing.core.scriptlanguage import ScriptLanguage
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.core.shapepr import ShapePr
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.rw.vml.vmldiagramreader import VmlDiagramReader
    from aspose.words_foss.rw.vml.vmlextrusionreader import VmlExtrusionReader
    from aspose.words_foss.rw.vml.vmlfillreader import VmlFillReader
    from aspose.words_foss.rw.vml.vmlnamevalue import VmlNameValue
    from aspose.words_foss.rw.vml.vmlpathreader import VmlPathReader
    from aspose.words_foss.rw.vml.vmlquantity import VmlQuantity
    from aspose.words_foss.rw.vml.vmlshadowreader import VmlShadowReader
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    imagedatautil = _lazy_import(globals(), 'imagedatautil', 'aspose.words_foss.model.drawing.core', 'imagedatautil')
    nrxxmlutil = _lazy_import(globals(), 'nrxxmlutil', 'aspose.words_foss.model.nrx', 'nrxxmlutil')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapetypelibrary = _lazy_import(globals(), 'shapetypelibrary', 'aspose.words_foss.model.drawing', 'shapetypelibrary')
    vmlcolor_mod = _lazy_import(globals(), 'vmlcolor_mod', 'aspose.words_foss.rw.vml', 'vmlcolor')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlolereader = _lazy_import(globals(), 'vmlolereader', 'aspose.words_foss.rw.vml', 'vmlolereader')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    warningstrings = _lazy_import(globals(), 'warningstrings', 'aspose.words_foss.model.document', 'warningstrings')
    zorderutil = _lazy_import(globals(), 'zorderutil', 'aspose.words_foss.model.nrx', 'zorderutil')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    Point = _lazy_import(globals(), 'Point', 'dotnet.drawing', 'Point')
    Size = _lazy_import(globals(), 'Size', 'dotnet.drawing', 'Size')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DiagramNodeKind = _lazy_import(globals(), 'DiagramNodeKind', 'aspose.words_foss.model.drawing.core.diagramnodekind', 'DiagramNodeKind')
    DiagramNodeLayout = _lazy_import(globals(), 'DiagramNodeLayout', 'aspose.words_foss.model.drawing.core.diagramnodelayout', 'DiagramNodeLayout')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    Formula = _lazy_import(globals(), 'Formula', 'aspose.words_foss.model.drawing.core.formula', 'Formula')
    GroupShape = _lazy_import(globals(), 'GroupShape', 'aspose.words_foss.model.drawing.groupshape', 'GroupShape')
    Handle = _lazy_import(globals(), 'Handle', 'aspose.words_foss.model.drawing.core.handle', 'Handle')
    HandlePoint = _lazy_import(globals(), 'HandlePoint', 'aspose.words_foss.model.drawing.core.handlepoint', 'HandlePoint')
    HandlePositionType = _lazy_import(globals(), 'HandlePositionType', 'aspose.words_foss.model.drawing.core.handlepositiontype', 'HandlePositionType')
    HandlePositionValue = _lazy_import(globals(), 'HandlePositionValue', 'aspose.words_foss.model.drawing.core.handlepositionvalue', 'HandlePositionValue')
    ImageDataCore = _lazy_import(globals(), 'ImageDataCore', 'aspose.words_foss.model.drawing.core.imagedatacore', 'ImageDataCore')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    PathInfo = _lazy_import(globals(), 'PathInfo', 'aspose.words_foss.model.drawing.core.pathinfo', 'PathInfo')
    PathPoint = _lazy_import(globals(), 'PathPoint', 'aspose.words_foss.model.drawing.core.pathpoint', 'PathPoint')
    PathRectangle = _lazy_import(globals(), 'PathRectangle', 'aspose.words_foss.model.drawing.core.pathrectangle', 'PathRectangle')
    PathType = _lazy_import(globals(), 'PathType', 'aspose.words_foss.model.drawing.core.pathtype', 'PathType')
    PathValue = _lazy_import(globals(), 'PathValue', 'aspose.words_foss.model.drawing.core.pathvalue', 'PathValue')
    ScriptLanguage = _lazy_import(globals(), 'ScriptLanguage', 'aspose.words_foss.model.drawing.core.scriptlanguage', 'ScriptLanguage')
    ShapeBase = _lazy_import(globals(), 'ShapeBase', 'aspose.words_foss.model.drawing.shapebase', 'ShapeBase')
    ShapePr = _lazy_import(globals(), 'ShapePr', 'aspose.words_foss.model.drawing.core.shapepr', 'ShapePr')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    VmlDiagramReader = _lazy_import(globals(), 'VmlDiagramReader', 'aspose.words_foss.rw.vml.vmldiagramreader', 'VmlDiagramReader')
    VmlExtrusionReader = _lazy_import(globals(), 'VmlExtrusionReader', 'aspose.words_foss.rw.vml.vmlextrusionreader', 'VmlExtrusionReader')
    VmlFillReader = _lazy_import(globals(), 'VmlFillReader', 'aspose.words_foss.rw.vml.vmlfillreader', 'VmlFillReader')
    VmlNameValue = _lazy_import(globals(), 'VmlNameValue', 'aspose.words_foss.rw.vml.vmlnamevalue', 'VmlNameValue')
    VmlPathReader = _lazy_import(globals(), 'VmlPathReader', 'aspose.words_foss.rw.vml.vmlpathreader', 'VmlPathReader')
    VmlQuantity = _lazy_import(globals(), 'VmlQuantity', 'aspose.words_foss.rw.vml.vmlquantity', 'VmlQuantity')
    VmlShadowReader = _lazy_import(globals(), 'VmlShadowReader', 'aspose.words_foss.rw.vml.vmlshadowreader', 'VmlShadowReader')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


def _from_base64_string(s: str) -> list[int]:
    # Convert.FromBase64String: whitespace is skipped, anything else invalid is a FormatException.
    stripped = "".join(c for c in s if c not in " \t\r\n")
    if re.fullmatch(r"[A-Za-z0-9+/]*={0,2}", stripped) is None:
        raise FormatException(
            "The input is not a valid Base-64 string as it contains a non-base 64 character, "
            "more than two padding characters, or an illegal character among the padding characters."
        )
    if len(stripped) % 4 != 0:
        raise FormatException("Invalid length for a Base-64 char array or string.")
    return list(base64.b64decode(stripped))


class VmlShapeReader(VmlShapeReaderBase, INrxVmlReader):
    __connect_locs_split_chars: list[str] = [',', ';']
    __max_group_nesting_level: int = 500

    @staticmethod
    def arc_size_to_adj_1(shape: ShapeBase, value: str) -> None:
        q = VmlQuantity(value)

        # The arcsize value in VML is percent but can be specified either as percent or fixed.
        if q.is_percent:
            percent = q.percent_to_int() / 100
        elif q.is_fixed:
            percent = convertutilcore.fixed_to_double(q.to_fixed())
        else:
            return

        # In the model arcsize is stored as adj1 value from 0 to coordsizewidth.
        adj1 = mathutil.double_to_int(percent * shape.coord_size_width)
        shape.set_shape_attr_internal(shapeattr.GeometryAdjust1, adj1)

    @staticmethod
    def create_border_with_color(vmlcolor: str) -> Border:
        border = Border()
        border.color_internal = vmlcolor_mod.vml_to_color(vmlcolor)
        return border

    @staticmethod
    def fill_line_pos_and_size(from_: list[VmlQuantity], to: list[VmlQuantity], shape: ShapeBase, isInGroup: bool) -> None:

        if shape.shape_type != ShapeType.Line:
            return

        vertices = shape.get_direct_shape_attr_internal(shapeattr.GeometryVertices)

        # Expected two vertices for the line.
        if vertices is None or len(vertices) < 2:
            vertices = [None] * 2

        # Populate vertices points with values according to "from" and "to" attributes values.
        from_val = VmlShapeReader.process_line_point(from_, True, isInGroup, shape)
        to_val = VmlShapeReader.process_line_point(to, False, isInGroup, shape)

        # Calculate and set line size and position.
        top = from_val.y.value if from_val.y.value < to_val.y.value else to_val.y.value
        left = from_val.x.value if from_val.x.value < to_val.x.value else to_val.x.value

        shape.left = float(left) if isInGroup else convertutilcore.twip_to_point(left)
        shape.top = float(top) if isInGroup else convertutilcore.twip_to_point(top)

        # WORDSNET-4811 Safe set of shape of props.
        delta_w = to_val.x.value - from_val.x.value
        shape.set_width_safe(abs(float(delta_w) if isInGroup else convertutilcore.twip_to_point(delta_w)))

        delta_h = to_val.y.value - from_val.y.value
        shape.set_height_safe(abs(float(delta_h) if isInGroup else convertutilcore.twip_to_point(delta_h)))

        # DOC format requires to populate geometry within the local coordinates.
        default_coord_size = 21600
        vertices[0] = PathPoint(default_coord_size if delta_w < 0 else 0,
                                default_coord_size if delta_h < 0 else 0)
        vertices[1] = PathPoint(default_coord_size if delta_w >= 0 else 0,
                                default_coord_size if delta_h >= 0 else 0)

        # Save vertices for cases when coordinates on existing model parameters can not describe the line.
        if delta_w < 0 or delta_h < 0:
            shape.set_shape_attr_internal(shapeattr.GeometryVertices, vertices)

    @staticmethod
    def get_coordinate(pos: float, isInGroup: bool) -> int:
        # WORDSNET-19773 Position of nested shape does not need the conversion to "twips".
        return mathutil.cast_double_to_int(pos) if isInGroup else convertutilcore.point_to_twip(pos)

    @staticmethod
    def get_default_units(context: IVmlShapeReaderContext) -> str:
        return VmlQuantity.PointUnits if context.group_nesting_level > 0 else VmlQuantity.PixelUnits

    @staticmethod
    def get_handle_value(value: str) -> HandlePositionValue:
        if value == "topLeft":
            return HandlePositionValue(HandlePositionType.LeftTop, 0)
        if value == "bottomRight":
            return HandlePositionValue(HandlePositionType.RightBottom, 0)
        if value == "center":
            return HandlePositionValue(HandlePositionType.Center, 0)

        # Process other values below.
        if value.startswith("@"):
            return HandlePositionValue(HandlePositionType.Formula, formatterpal.parse_int(value.lstrip('@')))

        if value.startswith("#"):
            return HandlePositionValue(HandlePositionType.Adjust, formatterpal.parse_int(value.lstrip('#')))

        return HandlePositionValue(HandlePositionType.Constant, formatterpal.parse_int(value))

    @staticmethod
    def get_path_value(value: str) -> PathValue:
        if value == "topLeft":
            return PathValue(0, True)
        if value == "bottomRight":
            return PathValue(1, True)
        if value == "center":
            return PathValue(2, True)

        # Process other values below.
        if value.startswith("@"):
            return PathValue(formatterpal.parse_int(value.lstrip('@')) + 3, True)

        if value.startswith("#"):
            return PathValue(formatterpal.parse_int(value.lstrip('#')) + 256, True)

        return PathValue(formatterpal.parse_int(value), False)

    @staticmethod
    def get_ref_operand(value: str) -> int:
        # WORDSNET-21467 Word ignores string case and reads both 'lineDrawn' and 'linedrawn'.
        value = value.lower()
        if value == "xcenter":
            return 0x140  # The x ordinate of the center of coordorigin, coordsize (x+w/2).
        elif value == "ycenter":
            return 0x141  # The y ordinate of the center of coordorigin, coordsize (y+h/2).
        elif value == "width":
            return 0x142  # The width defined by the coordsize attribute.
        elif value == "height":
            return 0x143  # The height defined by the coordsize attribute.
        elif value == "xlimo":
            return 0x153  # The x value of the limo attribute.
        elif value == "ylimo":
            return 0x154  # The y value of the limo attribute.
        elif value == "linedrawn":
            return 0x1fc  # unknown
        elif value == "pixellinewidth":
            # The line width in output device pixels.
            return 0x4f7
        elif value == "pixelwidth":
            return 0x4f8  # The width of the shape in device pixels.
        elif value == "pixelheight":
            return 0x4f9  # The height of the coordsize in device pixels.
        elif value == "emuwidth":
            return 0x4fc  # The width of the coordsize in EMUs.
        elif value == "emuheight":
            return 0x4fd  # The height of the coordsize in EMUs.
        elif value == "emuwidth2":
            return 0x4fe  # Half the width of the coordsize in EMUs.
        elif value == "emuheight2":
            return 0x4ff  # Half the height of the coordsize in EMUs.
        else:
            if value.startswith("@"):
                return formatterpal.parse_int(value.lstrip('@')) + 0x400  # formula reference
            elif value.startswith("#"):
                return formatterpal.parse_int(value.lstrip('#')) + 0x147  # adjustment reference
            else:
                raise InvalidOperationException("Unrecognized operand value in the formula.")

    @staticmethod
    def get_vertice_coordinate(coordinates: list[VmlQuantity], defaultCoord: int, index: int, isInGroup: bool) -> PathValue:
        if coordinates is None or index > (len(coordinates) - 1):
            return PathValue(defaultCoord)

        quantity = coordinates[index]

        if not quantity.is_distance:
            return PathValue(defaultCoord)

        if isInGroup:
            return PathValue(mathutil.double_to_int(quantity.distance_to_points()))
        return coordinates[index].distance_to_path_value()

    @staticmethod
    def get_x(isStartPoint: bool, shape: ShapeBase, defaultCoord: int, isInGroup: bool) -> int:
        pr = shape.shape_pr

        if isStartPoint:
            if pr.contains_key(shapeattr.Left):
                return VmlShapeReader.get_coordinate(shape.left, isInGroup)
            return defaultCoord
        else:
            if pr.contains_key(shapeattr.Left) and pr.contains_key(shapeattr.Width):
                return VmlShapeReader.get_coordinate(shape.left + shape.width, isInGroup)
            return defaultCoord

    @staticmethod
    def get_y(isStartPoint: bool, shape: ShapeBase, defaultCoord: int, isInGroup: bool) -> int:
        pr = shape.shape_pr

        if isStartPoint:
            if pr.contains_key(shapeattr.Top):
                return VmlShapeReader.get_coordinate(shape.top, isInGroup)
            return defaultCoord
        else:
            if pr.contains_key(shapeattr.Top) and pr.contains_key(shapeattr.Height):
                return VmlShapeReader.get_coordinate(shape.top + shape.height, isInGroup)
            return defaultCoord

    @staticmethod
    def process_fill_source(context: IVmlShapeReaderContext, shape: ShapeBase, sourcePath: str) -> bool:

        is_external_image = context.is_external_image(sourcePath)

        # andrnosk: WORDSNET-6001 Gif is converted to PNG as it is done for image data.
        if is_external_image:
            image_bytes = imagedatautil.load_image_bytes(
                context.get_relationship_target(sourcePath), context.document)
        else:
            image_bytes = ImageDataCore.get_image_bytes(context.get_bin_data(sourcePath))

        if image_bytes is None or len(image_bytes) == 0:
            return is_external_image

        shape.set_shape_attr_internal(shapeattr.FillImageBytes, image_bytes)
        return True

    @staticmethod
    def process_line_point(coordinates: list[VmlQuantity], isStartPoint: bool, isInGroup: bool, shape: ShapeBase) -> PathPoint:
        # Vertices store in coordinates which represented with "PathValue" type and these
        # values should be in "Twips".
        default_coord = 1000 if isInGroup else convertutilcore.point_to_twip(50)

        # MSW uses 0 as default for first vertice.
        default_coord = 0 if isStartPoint else default_coord

        x = VmlShapeReader.get_x(isStartPoint, shape, default_coord, isInGroup)
        y = VmlShapeReader.get_y(isStartPoint, shape, default_coord, isInGroup)

        coord_x = VmlShapeReader.get_vertice_coordinate(coordinates, x, 0, isInGroup)
        coord_y = VmlShapeReader.get_vertice_coordinate(coordinates, y, 1, isInGroup)

        return PathPoint(coord_x, coord_y)

    def read(self, context: IVmlShapeReaderContext) -> list[ShapeBase]:
        reader = context.xml_reader

        shapes: list[ShapeBase] = []

        dxa_origin = 0
        dya_origin = 0
        while reader.move_to_next_attribute():
            local_name = reader.local_name
            if local_name == "dxaOrig":
                dxa_origin = reader.value_as_int
            elif local_name == "dyaOrig":
                dya_origin = reader.value_as_int
            else:
                # Ignore.
                pass

        reader.move_to_element()
        tag_name = reader.local_name
        while reader.read_child(tag_name):
            cur_shape = VmlShapeReader.read_shape_level_element(context)
            # There are usually several shape level elements shapetype, shape, OLEObject,
            # some return null. WORDSNET-11137 current shape must not be within the list already.
            if cur_shape is not None and cur_shape not in shapes:
                shapes.append(cur_shape)

        # WORDSNET-28422 Deferred shape source resolution.
        if len(shapes) > 0 and isinstance(shapes[0], Shape):
            shape = shapes[0]
            possible_missing_src = context.get_missing_source(shape)

            if possible_missing_src is not None:
                shape.image_data.set_image_safe(context.get_bin_data(possible_missing_src))

        # WORDSNET-15024 Update shape bounds with dxaOrigin and dyaOrigin.
        if len(shapes) > 0:
            allowed_delta = 0.1
            shape = shapes[0]
            if dxa_origin > 0:
                # Picf.mx is an integer value so we round value and convert it back.
                mx = float(round(shape.width * 20 / dxa_origin * 1000))
                new_width = mx * dxa_origin / 1000 / 20
                width_delta = abs(new_width - shape.width)
                if width_delta > allowed_delta:
                    shape.set_width_safe(new_width)

            if dya_origin > 0:
                my = float(round(shape.height * 20 / dya_origin * 1000))
                new_height = my * dya_origin / 1000 / 20
                height_delta = abs(new_height - shape.height)
                if height_delta > allowed_delta:
                    shape.set_height_safe(new_height)

        return shapes

    @staticmethod
    def read_border(shape: ShapeBase, borderAttr: int, reader: NrxXmlReader) -> None:
        shape_pr = shape.shape_pr
        border = shape_pr.get_direct_attr(borderAttr)

        # If there is no border in shape yet, then create it.
        if border is None:
            border = Border()
            shape_pr.set_attr(borderAttr, border)

        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "type":
                border.line_style_internal = vmlenum.vml_to_line_style(value)
            elif name == "width":
                border.set_line_width_safe(formatterpal.parse_double(value) / 8)
                border.validate_none_border()
            elif name == "shadow":
                border.shadow = (value == "t")
            else:
                # Ignore other attributes.
                pass

    @staticmethod
    def read_callout(shape: ShapeBase, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "ext":
                # Always "edit", ignore.
                pass
            elif name == "type":
                shape.set_shape_attr_internal(shapeattr.CalloutType, vmlenum.vml_to_callout_type(value))
            elif name == "gap":
                VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.CalloutGap, value)
            elif name == "angle":
                shape.set_shape_attr_internal(shapeattr.CalloutAngle, vmlenum.vml_to_callout_angle(value))
            elif name == "drop":
                shape.set_shape_attr_internal(shapeattr.CalloutDropType, vmlenum.vml_to_callout_drop_type(value))
            elif name == "distance":
                VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.CalloutDropDistance, value)
            elif name == "length":
                VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.CalloutLength, value)
            elif name == "on":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutOn, value)
            elif name == "accentbar":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutAccentBar, value)
            elif name == "textborder":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutTextBorder, value)
            elif name == "minusx":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutMinusX, value)
            elif name == "minusy":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutMinusY, value)
            elif name == "dropauto":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutDropAuto, value)
            elif name == "lengthspecified":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.CalloutLengthSpecified, value)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                            VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def read_degrees(value: str) -> int:
        q = VmlQuantity(value)
        return q.degrees_to_fixed() if q.is_degrees else 0

    @staticmethod
    def read_distance_points(value: str, defaultValue: float, usePixelDefaultUnits: bool) -> float:
        # andrnosk: WORDSNET-7668 According to specification ECMA 376 (6.1.2.1 page 4362).
        # Upon height/weight specifying if no units are given, pixels (px) is assumed.
        # This rule is not applied for shapes and other elements inside group shape.
        q = VmlQuantity(value, VmlQuantity.PixelUnits if usePixelDefaultUnits else VmlQuantity.PointUnits)

        return q.distance_to_points() if q.is_distance else defaultValue

    @staticmethod
    def read_formula(eqn: str) -> Formula:
        # Formula consists of opcode and 1 to 3 operands, space delimited.
        formula_parts = eqn.split(' ')

        formula = Formula()

        formula.Operation = vmlenum.vml_to_operation(formula_parts[0])

        if len(formula_parts) > 1:
            value = formula_parts[1]

            # WORDSNET-10350 Value can be negative, so should check all integers, not only positive ones.
            if not formatterpal.is_integer(value):
                formula.Flags = formula.Flags | 0x20
                formula.Param1 = VmlShapeReader.get_ref_operand(value)
            else:
                # WORDSNET-10350 MSW converts all values to the values in range 0-65535.
                formula.Param1 = formatterpal.xml_to_int_as_unsigned(value)

        if len(formula_parts) > 2:
            value = formula_parts[2]

            if not formatterpal.is_integer(value):
                formula.Flags = formula.Flags | 0x40
                formula.Param2 = VmlShapeReader.get_ref_operand(value)
            else:
                formula.Param2 = formatterpal.xml_to_int_as_unsigned(value)

        if len(formula_parts) > 3:
            value = formula_parts[3]

            if not formatterpal.is_integer(value):
                formula.Flags = formula.Flags | 0x80
                formula.Param3 = VmlShapeReader.get_ref_operand(value)
            else:
                formula.Param3 = formatterpal.xml_to_int_as_unsigned(value)

        return formula

    @staticmethod
    def read_formulas(shape: ShapeBase, reader: NrxXmlReader) -> None:
        formula_list: list[Formula] = []

        while reader.read_child("formulas"):
            if reader.local_name == "f":  # v:f
                eqn = reader.read_attribute("eqn", "")
                if stringutil.has_chars(eqn):
                    formula_list.append(VmlShapeReader.read_formula(eqn))
            else:
                reader.ignore_element()

        formulas = list(formula_list)
        shape.set_shape_attr_internal(shapeattr.GeometryFormulas, formulas)

    @staticmethod
    def read_gfx_data(shape: ShapeBase, value: str, reader: NrxXmlReader) -> None:
        try:
            shape.set_shape_attr_internal(shapeattr.GfxData, _from_base64_string(value))
        except FormatException:
            reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes, warningstrings.CorruptedGfxData)

    @staticmethod
    def read_handle(reader: NrxXmlReader) -> Handle:
        h = Handle()

        # Set these values to 'empty' values.
        h.XMin = PathValue(-2147483648)
        h.XMax = PathValue(2147483647)

        h.YMin = PathValue(-2147483648)
        h.YMax = PathValue(2147483647)

        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "position":
                position = VmlShapeReader.read_handle_point(value)
                h.PositionX = position.x
                h.PositionY = position.y
            elif name == "switch":
                h.HasSwitch = True
            elif name == "polar":
                h.HasPolar = True
                polar = VmlShapeReader.read_path_point(value)
                h.PolarX = polar.x
                h.PolarY = polar.y
            elif name == "map":
                h.HasMap = True
                polar = VmlShapeReader.read_path_point(value)
                h.PolarX = polar.x
                h.PolarY = polar.y
            elif name == "radiusrange":
                h.HasRadiusRange = True
                range_ = VmlShapeReader.read_path_point(value)
                h.XMin = range_.x
                h.XMax = range_.y
            elif name == "xrange":
                h.HasXYRange = True
                range_ = VmlShapeReader.read_path_point(value)
                h.XMin = range_.x
                h.XMax = range_.y
            elif name == "yrange":
                h.HasXYRange = True
                range_ = VmlShapeReader.read_path_point(value)
                h.YMin = range_.x
                h.YMax = range_.y
            else:
                # Ignore other attributes.
                pass

        return h

    @staticmethod
    def read_handle_point(value: str) -> HandlePoint:
        subvalues = value.split(',')
        return HandlePoint(VmlShapeReader.get_handle_value(subvalues[0]),
                           VmlShapeReader.get_handle_value(subvalues[1]))

    @staticmethod
    def read_handles(shape: ShapeBase, reader: NrxXmlReader) -> None:
        handle_list: list[Handle] = []

        while reader.read_child("handles"):
            if reader.local_name == "h":  # v:h
                handle_list.append(VmlShapeReader.read_handle(reader))
            else:
                reader.ignore_element()

        handles = list(handle_list)
        shape.set_shape_attr_internal(shapeattr.GeometryHandles, handles)

    @staticmethod
    def read_image_data(shape: Shape, context: IVmlShapeReaderContext) -> None:
        reader = context.xml_reader

        has_id = reader.read_attribute("id", None) is not None
        has_src = reader.read_attribute("src", None) is not None

        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "id":  # r:id DOCX.
                if reader.prefix == "r":
                    VmlShapeReader.read_image_source(context, value, shape)
            elif name == "src":  # WordML.
                VmlShapeReader.read_image_source(context, value, shape)
            elif name == "pict":  # r:pict DOCX.
                # r:id - primary, r:pict - alternate. We import only in primary format,
                # but for v:image, r:pict is primary image source and we should read it.
                if not has_id and not has_src:
                    VmlShapeReader.read_image_source(context, value, shape)
            elif name == "href":  # r:href
                shape.set_shape_attr_internal(shapeattr.ImageSourceFullName,
                                              context.get_relationship_target(value))
            elif name == "title":  # o:title
                shape.set_shape_attr_internal(shapeattr.ImageTitle, value)
            elif name == "croptop":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageCropTop, value)
            elif name == "cropbottom":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageCropBottom, value)
            elif name == "cropleft":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageCropLeft, value)
            elif name == "cropright":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageCropRight, value)
            elif name == "chromakey":
                shape.set_shape_attr_internal(shapeattr.ImageTransparent, vmlcolor_mod.vml_to_color(value))
            elif name == "gain":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageContrast, value)
            elif name == "blacklevel":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageBrightness, value)
            elif name == "gamma":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ImageGamma, value)
            elif name == "grayscale":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.ImageGrayScale, value)
            elif name == "bilevel":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.ImageBiLevel, value)
            elif name == "embosscolor":
                shape.set_shape_attr_internal(shapeattr.ImageDblCrMod, vmlcolor_mod.vml_to_color(value))
            # WORDSNET-3801 The problem occurred because recolortarget attribute of image was not supported.
            elif name == "recolortarget":
                recolor_target = vmlcolor_mod.vml_to_color(value)
                recolor_target_value = (recolor_target.b << 16) + (recolor_target.g << 8) + recolor_target.r
                shape.set_shape_attr_internal(shapeattr.ImageRecolor, recolor_target_value)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                            VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def read_image_source(context: IVmlShapeReaderContext, value: str, shape: Shape) -> None:
        if stringutil.has_chars(value) and context.is_external_image(value):
            # If the relationship is external, it means the image is linked only.
            shape.set_shape_attr_internal(shapeattr.ImageSourceFullName, context.get_relationship_target(value))
        else:
            # If the relationship is internal, it refers to an image inside the package and
            # the link to the image will come in the href attribute.
            bin_data = context.get_bin_data(value)

            if bin_data is None:
                # Try to resolve shape source later.
                context.mark_missing_source(shape, value)
            else:
                shape.image_data.set_image_safe(context.get_bin_data(value))

    @staticmethod
    def read_ink(shape: ShapeBase, context: IVmlShapeReaderContext) -> None:
        reader = context.xml_reader

        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "i":
                shape.set_shape_attr_internal(shapeattr.InkData, _from_base64_string(value))
            elif name == "annotation":
                shape.set_shape_attr_internal(shapeattr.InkAnnotation, (value == "t"))
            else:
                # Ignore other attributes.
                pass

    @staticmethod
    def read_lock(shape: ShapeBase, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "ext":  # v:ext
                # Always "edit", ignore.
                pass
            elif name == "aspectratio":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LockAspectRatio, value)
            elif name == "verticies":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LockVertices, value)
            elif name == "text":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LockText, value)
            elif name == "shapetype":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LockShapeType, value)
            elif name == "grouping":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LockAgainstGrouping, value)
            else:
                # Ignore other attributes.
                pass

    @staticmethod
    def read_path(shape: ShapeBase, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "arrowok":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LineArrowHeadsOK, value)
            elif name == "fillok":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeometryFillOK, value)
            elif name == "strokeok":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeometryLineOK, value)
            elif name == "shadowok":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeometryShadowOK, value)
            elif name == "extrusionok":
                # WORDSNET-22286 Resilent reading of non-standard boolean values as false.
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeometryThreeDOK, value, False)
            elif name == "gradientshapeok":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeometryFillShadeShapeOK, value)
            elif name == "textpathok":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeometryGTextOK, value)
            elif name == "limo":
                limo = vmlutil.vml_to_int_array(value)
                x = limo[0] if len(limo) > 0 else 0
                y = limo[1] if len(limo) > 1 else 0
                shape.set_shape_attr_internal(shapeattr.GeometryXLimo, x)
                shape.set_shape_attr_internal(shapeattr.GeometryYLimo, y)
            elif name == "connecttype":  # o:connecttype
                shape.set_shape_attr_internal(shapeattr.GeometryConnectionSiteType,
                                              vmlenum.vml_to_connection_site_type(value))
            elif name == "connectlocs":  # o:connectlocs
                VmlShapeReader.set_connect_locs(shape, value)
            elif name == "connectangles":  # o:connectangles
                VmlShapeReader.set_connect_angles(shape, value)
            elif name == "textboxrect":
                VmlShapeReader.set_texbox_rect(shape, value)
            # andrnosk: WORDSNET-9633 Read Path Definition string containing the commands that define the shape's path.
            elif name == "v":
                VmlShapeReader.set_path(shape, value)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                            VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def read_path_point(value: str) -> PathPoint:
        subvalues = value.split(',')
        return PathPoint(
            VmlShapeReader.get_path_value(subvalues[0]),
            VmlShapeReader.get_path_value(subvalues[1]))

    @staticmethod
    def read_script_anchor(context: IVmlShapeReaderContext) -> Shape:
        shape = Shape(context.document)
        shape.set_shape_type(ShapeType.Image)

        # Set attributes that should be present by default.
        shape.set_shape_attr_internal(shapeattr.Print, False)
        shape.set_shape_attr_internal(shapeattr.LineOn, False)
        shape.set_shape_attr_internal(shapeattr.WrapType, WrapType.Inline)
        shape.set_shape_attr_internal(shapeattr.LockAgainstGrouping, True)
        shape.set_shape_attr_internal(shapeattr.Flip, FlipOrientation.None_)
        shape.set_shape_attr_internal(shapeattr.ImageTitle, "Normal")
        shape.set_shape_attr_internal(shapeattr.Hidden, True)
        shape.set_shape_attr_internal(shapeattr.ReallyHidden, False)

        shape.set_shape_attr_internal(shapeattr.ScriptAnchor, True)

        reader = context.xml_reader
        while reader.read_child("scriptAnchor"):
            value = reader.read_string()
            name = reader.local_name

            if name == "language":  # w:language
                shape.set_shape_attr_internal(shapeattr.ScriptLanguageName, value)
                script_language = vmlenum.vml_to_script_language(value)

                if script_language != ScriptLanguage.None_:
                    shape.set_shape_attr_internal(shapeattr.ScriptLanguage, script_language)
            elif name == "args":  # w:args
                shape.set_shape_attr_internal(shapeattr.ScriptType, value)
            elif name == "scriptText":  # w:scriptText
                shape.set_shape_attr_internal(shapeattr.ScriptText, value)
            else:
                reader.ignore_element()

        return shape

    @staticmethod
    def read_shape(context: IVmlShapeReaderContext, shape: ShapeBase) -> None:
        reader = context.xml_reader

        shape_element_name = reader.local_name

        id_ = None
        spid = None
        spt = None
        type_ = None

        # RESILIENCY 17731 - first read both 'to' and 'from' and then set shape's attributes.
        from_ = None
        to = None

        # Read shape attributes.
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "id":
                id_ = value
            elif name == "spid":  # o:spid
                spid = value
            elif name == "spt":
                spt = value
            elif name == "type":
                type_ = value
            elif name == "editas":
                shape.set_shape_attr_internal(shapeattr.EditAs, vmlenum.vml_to_edit_as(value))
            elif name == "alt":
                shape.set_shape_attr_internal(shapeattr.ShapeDescription, value)
            elif name == "style":
                VmlShapeReader.read_shape_style(shape, value, context, reader)
            elif name == "ole":  # o:ole
                # This attribute is set in WordML for inline OLE controls and objects.
                # It does not seem to be of any use during import. Hence, ignored.
                pass
            elif name == "bordertopcolor":  # o:bordertopcolor
                shape.set_shape_attr_internal(shapeattr.BorderTop, VmlShapeReader.create_border_with_color(value))
            elif name == "borderleftcolor":  # o:borderleftcolor
                shape.set_shape_attr_internal(shapeattr.BorderLeft, VmlShapeReader.create_border_with_color(value))
            elif name == "borderbottomcolor":  # o:borderbottomcolor
                shape.set_shape_attr_internal(shapeattr.BorderBottom, VmlShapeReader.create_border_with_color(value))
            elif name == "borderrightcolor":  # o:borderrightcolor
                shape.set_shape_attr_internal(shapeattr.BorderRight, VmlShapeReader.create_border_with_color(value))
            elif name == "allowincell":  # o:allowincell
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.AllowInCell, value)
            elif name == "allowoverlap":  # o:allowoverlap
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.AllowOverlap, value)
            elif name == "coordorigin":
                if stringutil.has_chars(value):
                    values = vmlutil.vml_to_int_array(value)
                    x = values[0] if len(values) > 0 else 0
                    y = values[1] if len(values) > 1 else 0
                    shape.coord_origin = Point(x, y)
            elif name == "coordsize":
                if stringutil.has_chars(value):
                    values = vmlutil.vml_to_int_array(value)
                    width = values[0] if len(values) > 0 else 0
                    height = values[1] if len(values) > 1 else 0
                    coord_size = Size(width, height)
                else:
                    # WORDSNET-4014 Index was outside the bounds of the array.
                    # RK coordsize is an empty string in this file. MS Word seems to default to 1000.
                    coord_size = Size(1000, 1000)
                shape.set_coord_size_safe(coord_size)
            elif name == "adj":
                VmlShapeReader.set_adjustments(shape, value)
            elif name == "path":
                VmlShapeReader.set_path(shape, value)
            elif name == "points":
                VmlShapeReader.set_points(shape, value)
            elif name == "preferrelative":  # o:preferrelative
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.PreferRelativeResize, value)
            elif name == "fill" or name == "filled":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.Filled, value)
            elif name == "fillcolor":
                shape.set_shape_attr_internal(shapeattr.FillColor, vmlcolor_mod.vml_to_color(value))

                base_color = vmlcolor_mod.get_base_color(value)
                if base_color is not None:
                    shape.set_shape_attr_internal(shapeattr.FillColorExt, base_color)
                color_modifier = vmlcolor_mod.get_color_modifier(value)
                if color_modifier != 0:
                    shape.set_shape_attr_internal(shapeattr.FillColorExtMod, color_modifier)
            elif name == "dgmlayout":  # o:dgmlayout
                shape.set_shape_attr_internal(shapeattr.DiagramNodeLayout, DiagramNodeLayout(reader.value_as_int))
            elif name == "dgmnodekind":  # o:dgmnodekind
                shape.set_shape_attr_internal(shapeattr.DiagramNodeKind, DiagramNodeKind(reader.value_as_int))
            elif name == "connectortype":  # o:connectortype
                shape.set_shape_attr_internal(shapeattr.ConnectorType, vmlenum.vml_to_connector_type(value))
            elif name == "stroked":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LineOn, value)
            elif name == "strokecolor":
                shape.set_shape_attr_internal(shapeattr.LineColor, vmlcolor_mod.vml_to_color(value))

                base_stroke_color = vmlcolor_mod.get_base_color(value)
                if base_stroke_color is not None:
                    shape.set_shape_attr_internal(shapeattr.LineColorExt, base_stroke_color)
                color_stroke_modifier = vmlcolor_mod.get_color_modifier(value)
                if color_stroke_modifier != 0:
                    shape.set_shape_attr_internal(shapeattr.LineColorExtMod, color_stroke_modifier)
            elif name == "strokeweight":
                VmlShapeReader.set_stroke_weight(shape, value)
            elif name == "insetpen":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.LineInsetPen, value)
            elif name == "href":
                shape.set_shape_attr_internal(shapeattr.HyperlinkAddress, value)
            elif name == "target":
                shape.set_shape_attr_internal(shapeattr.HyperlinkTarget, value)
            elif name == "title":
                shape.set_shape_attr_internal(shapeattr.ScreenTip, value)
            elif name == "bullet":
                # WordML only?
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.PictureBullet, value)
            elif name == "button":  # o:button
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.Button, value)
            elif name == "oleicon":  # o:oleicon
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.OleIcon, value)
            elif name == "bwmode":  # o:bwmode
                shape.set_shape_attr_internal(shapeattr.BWMode, vmlenum.vml_to_bw_mode(value))
            elif name == "bwpure":  # o:bwpure
                shape.set_shape_attr_internal(shapeattr.BWPure, vmlenum.vml_to_bw_mode(value))
            elif name == "bwnormal":  # o:bwnormal
                shape.set_shape_attr_internal(shapeattr.BWNormal, vmlenum.vml_to_bw_mode(value))
            elif name == "hr":  # o:hr
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.HROn, value)
            elif name == "hrstd":  # o:hrstd
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.HRStandard, value)
            elif name == "hrnoshade":  # o:hrnoshade
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.HRNoShade, value)
            elif name == "hrpct":  # o:hrpct
                if stringutil.has_chars(value):
                    shape.set_shape_attr_internal(shapeattr.HRPct,
                                                  mathutil.cast_double_to_int(formatterpal.parse_double(value)))
            elif name == "hralign":  # o:hralign
                shape.set_shape_attr_internal(shapeattr.HRAlign, vmlenum.vml_to_hr_align(value))
            elif name == "from":
                if shape.shape_type == ShapeType.Line:
                    from_ = VmlShapeReaderBase.vml_to_quantity_array(value, VmlShapeReader.get_default_units(context))
            elif name == "to":
                if shape.shape_type == ShapeType.Line:
                    to = VmlShapeReaderBase.vml_to_quantity_array(value, VmlShapeReader.get_default_units(context))
            elif name == "arcsize":
                VmlShapeReader.arc_size_to_adj_1(shape, value)
            elif name == "wrapcoords":
                wrap_points = VmlShapeReader.read_wrap_polygon(reader.value)
                if wrap_points is not None:
                    shape.set_shape_attr_internal(shapeattr.WrapPolygonVertices, wrap_points)
            elif name == "equationxml":
                shape.set_shape_attr_internal(shapeattr.EquationXML, Encoding.UTF8.get_bytes(value))
            elif name == "gfxdata":
                VmlShapeReader.read_gfx_data(shape, value, reader)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                            VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

        # AN: Set from and to of line shape here to fix the issue WORDSNET-17731.
        # WORDSNET-14928 Preserve vertices of the line to avoid inversion of the slope.
        VmlShapeReader.fill_line_pos_and_size(from_, to, shape, context.group_nesting_level > 0)

        # Model ShapeType attribute corresponds to 'o:spt' element.
        if stringutil.has_chars(spt):
            # Local spt is defined so set it as ShapeType.
            VmlShapeReader.set_shape_type(shape, spt)
        elif stringutil.has_chars(type_):
            # Local 'spt' is not defined but 'type' is defined instead. Try to find corresponding local shape type.
            shape_type_pr = context.get_shape_type_pr(type_)
            if shape_type_pr is not None and shape_type_pr.contains(shapeattr.ShapeType):
                # Corresponding shape type found, obtain 'spt' value from it.
                shape.set_shape_attr_internal(shapeattr.ShapeType, shape_type_pr[shapeattr.ShapeType])
            else:
                # Local shape type is not found; leave it without changes.

                # WORDSNET-13556 Get shape properties form template when spt is missing.
                if shape_type_pr is not None:
                    shape_pr = ShapePr()
                    shape_type_pr.expand_to(shape_pr)
                    shape.shape_pr.expand_to(shape_pr)
                    shape.shape_pr = shape_pr

                VmlShapeReader.set_shape_type(shape, type_)
                # WORDSNET-26377 ShapeType in the direct attribute shall also be validated.
                if shape_type_pr is not None:
                    VmlShapeReader.validate_shape_type(shape.shape_pr)

        # Set shape id and name.
        if stringutil.has_chars(spid):
            # RK VML shape has spid. In this case spid is "_x000_s1112" and it becomes shape id in the model.
            VmlShapeReader.set_identifier_attr_safe(shape, shapeattr.ShapeId, spid)
            # If id is present, it becomes the shape name.
            if stringutil.has_chars(id_):
                shape.name = id_
        elif stringutil.has_chars(id_):
            # RK VML spid is missing. In this case id is usually "_x000_s1112" and becomes shape id in the model.
            VmlShapeReader.set_identifier_attr_safe(shape, shapeattr.ShapeId, id_)

        # It is important to add the shape to the map using the original "id" value read from VML because
        # we cannot parse it into a model shape id in documents created by some 3rd party generators.
        if stringutil.has_chars(id_):
            context.add_to_shape_map(id_, shape)

        # WORDSNET-24467 Fix Shape type for GroupShape.
        if shape.node_type == NodeType.GroupShape and shape.shape_type == ShapeType.Image:
            shape.set_shape_type(ShapeType.Group)

        # Read shape child elements.
        is_continue_reading = True
        is_next_child_already_read = False
        while True:
            if not is_next_child_already_read:
                is_continue_reading = reader.read_child(shape_element_name)

            if not is_continue_reading:
                break

            is_next_child_already_read = False
            name = reader.local_name

            if name == "ink":
                VmlShapeReader.read_ink(shape, context)
            elif name == "binData":
                # WordML only?
                context.read_bin_data()
            elif name == "fill":  # v:fill
                VmlFillReader.read_fill(shape, context)
            elif name == "stroke":  # v:stroke
                VmlShapeReader.read_stroke(shape, context)
            elif name == "imagedata" or name == "imageData":  # v:imagedata
                if not shape.is_group:
                    shape_inst = shape
                    VmlShapeReader.read_image_data(shape_inst, context)

                    # andrnosk: WORDSNET-5198 Image disappears after rendering the document.
                    # If Shape has image it means that ShapeType cannot be NonPrimitive.
                    # So we need to set o:spt=100 it is equivalent of ShapeType.CustomShape.
                    if shape_inst.has_image and shape.shape_type == ShapeType.NonPrimitive:
                        shape.set_shape_attr_internal(shapeattr.ShapeType, ShapeType.CustomShape)
            elif name == "signatureline":  # o:signatureline
                VmlShapeReader.read_signature_line(shape, reader)
            elif name == "shadow":  # v:shadow
                VmlShadowReader.read_shadow(shape, reader)
            elif name == "extrusion":  # o:extrusion
                VmlExtrusionReader.read_extrusion(shape, reader)
            elif name == "formulas":  # v:formulas
                VmlShapeReader.read_formulas(shape, reader)
            elif name == "path":  # v:path
                VmlShapeReader.read_path(shape, reader)
            elif name == "textpath":  # v:textpath
                VmlShapeReader.read_text_path(shape, reader)
            elif name == "handles":  # v:handles
                VmlShapeReader.read_handles(shape, reader)
            elif name == "lock":  # o:lock
                VmlShapeReader.read_lock(shape, reader)
            elif name == "textbox":  # v:textbox
                is_next_child_already_read = VmlShapeReader.read_textbox(context, shape)
            elif name == "diagram":  # o:diagram
                VmlDiagramReader.read_diagram(shape, reader)
            elif name == "callout":  # o:callout
                VmlShapeReader.read_callout(shape, reader)
            elif name == "wrap":  # w10:wrap
                VmlShapeReader.read_wrap(shape, reader)
            elif name == "anchorlock":  # w10:anchorlock
                shape.set_shape_attr_internal(shapeattr.AnchorLocked, True)
            elif name == "bordertop":  # w10:bordertop
                VmlShapeReader.read_border(shape, shapeattr.BorderTop, reader)
            elif name == "borderleft":  # w10:borderleft
                VmlShapeReader.read_border(shape, shapeattr.BorderLeft, reader)
            elif name == "borderbottom":  # w10:borderbottom
                VmlShapeReader.read_border(shape, shapeattr.BorderBottom, reader)
            elif name == "borderright":  # w10:borderright
                VmlShapeReader.read_border(shape, shapeattr.BorderRight, reader)
            else:
                if shape.shape_type == ShapeType.Group:
                    # WORDSNET-26597 Limit maximum allowed group nesting level.
                    if context.group_nesting_level < VmlShapeReader.__max_group_nesting_level:
                        # Flag is used to determine whether shape is inside group shape,
                        # to decide whether is required to use default units upon reading.
                        context.group_nesting_level += 1

                        # Read child shapes of a group shape.
                        shape_child = VmlShapeReader.read_shape_level_element(context)
                        if shape_child is not None:
                            shape.append_child_for_load(shape_child)

                        context.group_nesting_level -= 1
                else:
                    reader.ignore_element()

        # andrnosk: WORDSNET-4576 Sometimes shape has zero size, in this case it might become invisible
        # during export, so need to update size and position of shape.
        if shape.requires_bounds_recalculation():
            shape.update_size_and_position()

        # WORDSNET-22742 Deferred binding of the fill sources.
        # In case some bindings were unavailable at the time the markup was parsed.
        VmlShapeReader.resolve_fill_sources(context)

    @staticmethod
    def read_shape_level_element(context: IVmlShapeReaderContext) -> ShapeBase:
        shape = None

        reader = context.xml_reader
        name = reader.local_name
        if name == "shapetype":
            # [ECMA-376] M.5.4 ShapeType Element.
            # The ShapeType element defines a definition, or template, for a shape.
            # Currently these shape types used only to obtain valid "o:spt" value.
            id_ = reader.read_attribute("id", None)
            shape_pr = VmlShapeReader.read_shape_type(context)
            VmlShapeReader.validate_shape_type(shape_pr)
            context.add_shape_type(id_, shape_pr)
        elif name == "binData":
            # WordML only.
            context.read_bin_data()
        elif name == "group":
            shape = GroupShape(context.document)
            VmlShapeReader.read_shape(context, shape)
        elif name == "shape" or name == "polyline" or name == "image":
            shape = Shape(context.document)
            VmlShapeReader.read_shape(context, shape)
        elif name == "rect":
            shape = Shape(context.document, ShapeType.Rectangle)
            VmlShapeReader.read_shape(context, shape)
        elif name == "roundrect":
            shape = Shape(context.document, ShapeType.RoundRectangle)
            VmlShapeReader.read_shape(context, shape)
        elif name == "line":
            shape = Shape(context.document, ShapeType.Line)
            VmlShapeReader.read_shape(context, shape)
        elif name == "oval":
            shape = Shape(context.document, ShapeType.Ellipse)
            VmlShapeReader.read_shape(context, shape)
        elif name == "scriptAnchor":
            # This is not defined in DOCX, but we still read it. Maybe they will fix the spec.
            shape = VmlShapeReader.read_script_anchor(context)
        elif name == "arc" or name == "curve":
            # These exist in schema but never seen in WordML. Ignore for now.
            reader.ignore_element()
        elif name == "ocx":  # w:ocx
            # WordML only?
            # This appears after v:shape and contains additional OLE-related data for the shape.
            shape = vmlolereader.read_wml_control(context)
        elif name == "control":
            shape = vmlolereader.read_docx_control(context)
        elif name == "OLEObject":
            # This appears after v:shape and contains additional OLE-related data for the shape.
            vmlolereader.read_ole_object(context)
        else:
            reader.ignore_element()

        # WORDSNET-22742 Deferred binding of the fill sources.
        # In case some bindings were unavailable at the time the markup was parsed.
        VmlShapeReader.resolve_fill_sources(context)

        return shape

    @staticmethod
    def read_shape_style(shape: ShapeBase, style: str, context: IVmlShapeReaderContext, reader: NrxXmlReader) -> None:
        props = VmlShapeReader.vml_to_name_value_array(style)

        is_inline = True

        for prop in props:
            name = prop.name
            value = prop.value

            if name == "position" and value == "absolute":
                # alexnosk Part of WORDSNET-8783 Fix: If position of shape is set to absolute, set wrap type to none.
                # Later we will check whether wrap type is set in direct attributes and determine whether it should be reset.
                shape.set_shape_attr_internal(shapeattr.WrapType, WrapType.None_)
                is_inline = False

            VmlShapeReader.read_shape_style_property(shape, name, value, context, reader)

        if is_inline:
            shape.set_shape_attr_internal(shapeattr.WrapType, WrapType.Inline)

    @staticmethod
    def read_shape_style_property(shape: ShapeBase, name: str, value: str, context: IVmlShapeReaderContext, reader: NrxXmlReader) -> None:
        in_group = context.group_nesting_level > 0

        if name == "text-align":
            # Not found. Ignored.
            pass
        elif name == "top" or name == "margin-top":
            shape.top = VmlShapeReader.read_distance_points(value, 0.0, not in_group)
        elif name == "left" or name == "margin-left":
            shape.left = VmlShapeReader.read_distance_points(value, 0.0, not in_group)
        elif name == "width":
            # Do not apply default units for elements inside group shape.
            shape.set_width_safe(VmlShapeReader.read_distance_points(value, ShapeBase.InvalidShapeSizeDefault, not in_group))
        elif name == "height":
            shape.set_height_safe(VmlShapeReader.read_distance_points(value, ShapeBase.InvalidShapeSizeDefault, not in_group))
        elif name == "rotation":
            shape.set_shape_attr_internal(shapeattr.TransformRotation, VmlShapeReader.read_degrees(value))
        elif name == "flip":
            # WORDSNET-14444 In the document flip is specified two times, MS Word takes in account both.
            flip = vmlenum.vml_to_flip_orientation(value)
            if shape.get_direct_shape_attr_internal(shapeattr.Flip) is not None:
                flip = flip | FlipOrientation(shape.get_direct_shape_attr_internal(shapeattr.Flip))

            shape.set_shape_attr_internal(shapeattr.Flip, flip)
        elif name == "visibility":
            VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.Hidden, "hidden", "visible", value)
        elif name == "z-index":
            # WORDSNET-14636 Implement reading of the non-numeric value "auto" for "z-index" attribute.
            if stringutil.equals_ignore_case(value, "auto"):
                z_index = 0
            else:
                # WORDSNET-22259 Resilient reading of Int64 values (truncating for a while).
                z_index = zorderutil.truncate_long_to_int(formatterpal.parse_int_64(value))

            if z_index < 0:
                shape.set_shape_attr_internal(shapeattr.BehindText, True)

            # Store z-index in the ZOrder property, it will be recalculated after the document is loaded.
            # For DOCX convert using z-index base values.
            shape.z_order = zorderutil.z_index_to_z_order(z_index, shape.behind_text)

            context.add_to_z_order_list(shape)
        elif name == "mso-wrap-edited":
            VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.EditedWrap, value)
        elif name == "mso-wrap-distance-left":
            VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.DistanceLeft, value)
        elif name == "mso-wrap-distance-top":
            VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.DistanceTop, value)
        elif name == "mso-wrap-distance-right":
            VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.DistanceRight, value)
        elif name == "mso-wrap-distance-bottom":
            VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.DistanceBottom, value)
        elif name == "mso-position-horizontal":
            shape.set_shape_attr_internal(shapeattr.HorizontalAlignment,
                                          styleconvertutil.xml_to_horizontal_alignment(value))
        elif name == "mso-position-horizontal-relative":
            shape.set_shape_attr_internal(shapeattr.RelativeHorizontalPosition,
                                          styleconvertutil.xml_to_relative_horizontal_position(value))
        elif name == "mso-position-vertical":
            shape.set_shape_attr_internal(shapeattr.VerticalAlignment,
                                          styleconvertutil.xml_to_vertical_alignment(value))
        elif name == "mso-position-vertical-relative":
            shape.set_shape_attr_internal(
                shapeattr.RelativeVerticalPosition,
                styleconvertutil.xml_to_relative_vertical_position(value, RelativeVerticalPosition.TextFrameDefault))
        elif name == "mso-wrap-style":
            shape.set_shape_attr_internal(shapeattr.TextboxWrapMode, vmlenum.vml_to_textbox_wrap_mode(value))
        elif name == "position":
            # andrnosk: Ignored. We do not need to read this attribute, because we write it depending on wrap type.
            pass
        elif name == "v-text-anchor":
            shape.set_shape_attr_internal(shapeattr.TextboxAnchor, vmlenum.vml_to_textbox_anchor(value))
        # These are available since Word 2007 and specify shape position and size in percent.
        # WORDSNET-21025 MS Word ignores the decimal part of mso-XXX-percent values.
        elif name == "mso-left-percent":
            shape.set_shape_attr_internal(shapeattr.LeftPercent, formatterpal.xml_to_int(value))
        elif name == "mso-top-percent":
            shape.set_shape_attr_internal(shapeattr.TopPercent, formatterpal.xml_to_int(value))
        elif name == "mso-width-percent":
            shape.set_shape_attr_internal(shapeattr.WidthPercent, formatterpal.xml_to_int(value))
        elif name == "mso-height-percent":
            shape.set_shape_attr_internal(shapeattr.HeightPercent, formatterpal.xml_to_int(value))
        elif name == "mso-width-relative":
            shape.set_shape_attr_internal(shapeattr.RelativeWidth, styleconvertutil.xml_to_relative_width(value))
        elif name == "mso-height-relative":
            shape.set_shape_attr_internal(shapeattr.RelativeHeight, styleconvertutil.xml_to_relative_height(value))
        else:
            reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                        VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def read_shape_type(context: IVmlShapeReaderContext) -> ShapePr:
        shape = Shape(context.document)
        VmlShapeReader.read_shape(context, shape)
        return shape.shape_pr

    @staticmethod
    def read_signature_line(shape: ShapeBase, reader: NrxXmlReader) -> None:
        shape.set_shape_attr_internal(shapeattr.SigSetupShowSignDate, True)
        while reader.move_to_next_attribute():
            name = reader.local_name

            if name == "addlxml":
                shape.set_shape_attr_internal(shapeattr.SigSetupAddlXml, reader.value)
            elif name == "allowcomments":
                shape.set_shape_attr_internal(shapeattr.SigSetupAllowComments, reader.value_as_bool)
            elif name == "ext":
                # ignore this element.
                pass
            elif name == "id":
                shape.set_shape_attr_internal(shapeattr.SigSetupId, reader.value)
            elif name == "issignatureline":
                shape.set_shape_attr_internal(shapeattr.IsSignatureLine, reader.value_as_bool)
            elif name == "provid":
                shape.set_shape_attr_internal(shapeattr.SigSetupProvId, reader.value)
            elif name == "showsigndate":
                shape.set_shape_attr_internal(shapeattr.SigSetupShowSignDate, reader.value_as_bool)
            elif name == "signinginstructions":
                shape.set_shape_attr_internal(shapeattr.SigSetupSignInst, reader.value)
            elif name == "signinginstructionsset":
                shape.set_shape_attr_internal(shapeattr.SigSetupSignInstSet, reader.value_as_bool)
            elif name == "sigprovurl":
                shape.set_shape_attr_internal(shapeattr.SigSetupProvUrl, reader.value)
            elif name == "suggestedsigner":
                shape.set_shape_attr_internal(shapeattr.SigSetupSuggSigner, reader.value)
            elif name == "suggestedsigner2":
                shape.set_shape_attr_internal(shapeattr.SigSetupSuggSigner2, reader.value)
            elif name == "suggestedsigneremail":
                shape.set_shape_attr_internal(shapeattr.SigSetupSuggSignerEmail, reader.value)
            else:
                reader.warn(WarningType.UnexpectedContent, WarningSource.Shapes,
                            warningstrings.UnexpectedTagOrAttribute.format(reader.local_name))

    @staticmethod
    def read_stroke(shape: ShapeBase, context: IVmlShapeReaderContext) -> None:
        reader = context.xml_reader
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "id" or name == "src":  # r:id - DOCX, src - WordML.
                # DOCX only.
                bin_data = context.get_bin_data(value)
                shape.set_shape_attr_internal(shapeattr.LineImageBytes, bin_data)
            elif name == "title":  # o:title
                if shape.shape_pr.get_direct_attr(shapeattr.LineFillBlipName) is None:
                    shape.set_shape_attr_internal(shapeattr.LineFillBlipName, value)
            elif name == "joinstyle":
                shape.set_shape_attr_internal(shapeattr.LineJoinStyle, vmlenum.vml_to_join_style(value))
            elif name == "dashstyle":
                shape.set_shape_attr_internal(shapeattr.LineDashStyle, vmlenum.vml_to_dash_style(value))
            elif name == "linestyle":
                shape.set_shape_attr_internal(shapeattr.LineStyle, vmlenum.vml_to_shape_line_style(value))
            elif name == "endcap":
                shape.set_shape_attr_internal(shapeattr.LineEndCapStyle, vmlenum.vml_to_end_cap(value))
            elif name == "startarrow":
                shape.set_shape_attr_internal(shapeattr.LineStartArrow, vmlenum.vml_to_arrow_type(value))
            elif name == "startarrowwidth":
                shape.set_shape_attr_internal(shapeattr.LineStartArrowWidth, vmlenum.vml_to_arrow_width(value))
            elif name == "startarrowlength":
                shape.set_shape_attr_internal(shapeattr.LineStartArrowLength, vmlenum.vml_to_arrow_length(value))
            elif name == "endarrow":
                shape.set_shape_attr_internal(shapeattr.LineEndArrow, vmlenum.vml_to_arrow_type(value))
            elif name == "endarrowwidth":
                shape.set_shape_attr_internal(shapeattr.LineEndArrowWidth, vmlenum.vml_to_arrow_width(value))
            elif name == "endarrowlength":
                shape.set_shape_attr_internal(shapeattr.LineEndArrowLength, vmlenum.vml_to_arrow_length(value))
            elif name == "opacity":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.LineOpacity, value)
            elif name == "color":
                # WORDSNET-11252 Seems, MS Word reads this attribute, but does not write this again to stroke element
                # upon resaving. Instead, it overrides 'strokecolor' attribute with this color.
                shape.set_shape_attr_internal(shapeattr.LineColor, vmlcolor_mod.vml_to_color(value))
            elif name == "color2":
                shape.set_shape_attr_internal(shapeattr.LineBackColor, vmlcolor_mod.vml_to_color(value))

                base_color = vmlcolor_mod.get_base_color(value)
                if base_color is not None:
                    shape.set_shape_attr_internal(shapeattr.LineBackColorExt, base_color)
                color_modifier = vmlcolor_mod.get_color_modifier(value)
                if color_modifier != 0:
                    shape.set_shape_attr_internal(shapeattr.LineBackColorExtMod, color_modifier)
            elif name == "filltype":
                shape.set_shape_attr_internal(shapeattr.LineFillType, vmlenum.vml_to_line_fill_type(value))
            elif name == "on":
                shape.set_shape_attr_internal(shapeattr.LineOn, reader.value_as_bool)
            elif name == "weight":
                VmlShapeReader.set_stroke_weight(shape, value)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                            VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def read_text_path(shape: ShapeBase, reader: NrxXmlReader) -> None:
        # The following attributes are 'true' by default for all GeoText(TextPath) shapes.
        shape.set_shape_attr_internal(shapeattr.GeoTextOn, True)
        shape.set_shape_attr_internal(shapeattr.GeoTextStretch, True)

        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "on":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextOn, value)
            elif name == "style":
                VmlShapeReader.read_text_path_style(shape, value)
            elif name == "fitshape":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextStretch, value)
            elif name == "trim":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextShrinkFit, value)
            elif name == "fitpath":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextBestFit, value)
            elif name == "xscale":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextDxMeasure, value)
            elif name == "string":
                shape.set_shape_attr_internal(shapeattr.GeoTextText, value)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes,
                            VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def read_text_path_style(shape: ShapeBase, style: str) -> None:
        props = VmlShapeReader.vml_to_name_value_array(style)

        for prop in props:
            value = prop.value
            name = prop.name

            if name == "font-family":
                # Normally in MS generated WordML the font-family name is enclosed in double quotes (").
                # But we should expect it to be enclosed in single quotes(') as well.
                shape.set_shape_attr_internal(shapeattr.GeoTextFont, value.strip('"\''))
            elif name == "font-size":
                # andrnosk: Pass UseDefaultUnits=false because according to specification ECMA 376 6.1.2.23
                # the font size is always defined in points.
                shape.set_shape_attr_internal(
                    shapeattr.GeoTextSize,
                    convertutilcore.double_to_fixed(
                        VmlShapeReader.read_distance_points(value, ShapePr.GeoTextSizeDefault, False)))
            elif name == "font-style":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextItalic, "italic", "normal", value)
            elif name == "font-weight":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextBold, "bold", "normal", value)
            elif name == "font-variant":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextSmallCaps, "small-caps", "normal", value)
            elif name == "text-decoration":
                if value == "underline":
                    shape.set_shape_attr_internal(shapeattr.GeoTextUnderline, True)
                elif value == "line-through":
                    shape.set_shape_attr_internal(shapeattr.GeoTextStrikeThrough, True)
                else:
                    # Skip other values.
                    pass
            elif name == "mso-text-shadow":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextShadow, "auto", "normal", value)
            elif name == "v-text-align":
                shape.set_shape_attr_internal(shapeattr.GeoTextAlign, vmlenum.vml_to_text_path_alignment(value))
            elif name == "v-text-spacing-mode":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextTight, "tightening", "tracking", value)
            elif name == "v-text-spacing":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.GeoTextSpacing, value)
            elif name == "v-text-kern":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextKerning, value)
            elif name == "v-text-reverse":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextReverseRows, value)
            elif name == "v-same-letter-heights":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextNormalize, value)
            elif name == "v-rotate-letters":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.GeoTextVertical, value)
            else:
                # Ignore others.
                pass

    @staticmethod
    def read_textbox(context: IVmlShapeReaderContext, shape: ShapeBase) -> bool:
        reader = context.xml_reader

        while reader.move_to_next_attribute():
            name = reader.local_name
            if name == "style":
                VmlShapeReader.read_textbox_style(shape, reader.value)
            elif name == "inset":
                VmlShapeReader.set_inset(shape, reader.value)
            else:
                # Ignore other attributes.
                pass

        # When shape is loaded, it is not added to the document tree immediately,
        # it is returned to the caller and the caller adds it to the tree.
        return context.read_textbox_content(shape)

    @staticmethod
    def read_textbox_style(shape: ShapeBase, style: str) -> None:
        props = VmlShapeReader.vml_to_name_value_array(style)

        layout_flow = None
        layout_flow_alt = None

        for prop in props:
            value = prop.value
            name = prop.name

            if name == "layout-flow":
                layout_flow = value
            elif name == "mso-layout-flow-alt":
                layout_flow_alt = value
            elif name == "mso-fit-shape-to-text":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TextboxFitShapeToText, value)
            elif name == "mso-next-textbox":
                # Textboxes linked by "id" rather than by "spid" in DOCX.
                shape.set_shape_attr_internal(shapeattr.Sys_TextboxNextShapeIdRaw, value.strip('#'))
            else:
                # Ignore other properties.
                pass

        if layout_flow is not None:
            if layout_flow == "vertical" and layout_flow_alt == "bottom-to-top":
                shape.set_shape_attr_internal(shapeattr.TextboxLayoutFlow, LayoutFlow.BottomToTop)
            else:
                shape.set_shape_attr_internal(shapeattr.TextboxLayoutFlow, vmlenum.vml_to_layout_flow(layout_flow))

    @staticmethod
    def read_wml_background(context: IVmlShapeReaderContext) -> None:
        shape = Shape(context.document, ShapeType.Rectangle)
        context.document.set_background_shape_safe(shape)

        reader = context.xml_reader
        while reader.read_child("bgPict"):
            name = reader.local_name
            if name == "binData":  # w:binData
                context.read_bin_data()
            elif name == "background":  # w:background
                if reader.prefix == "w":
                    VmlShapeReader.read_wml_background_core(context, shape)
                elif reader.prefix == "v":
                    VmlShapeReader.read_shape(context, shape)
            else:
                reader.ignore_element()

    @staticmethod
    def read_wml_background_core(context: IVmlShapeReaderContext, shape: ShapeBase) -> None:
        reader = context.xml_reader
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name
            if name == "bgcolor":  # w:bgcolor
                if value != "white":
                    shape.set_shape_attr_internal(shapeattr.FillColor, vmlcolor_mod.vml_to_color(value))
            elif name == "background":  # w:background
                shape.set_shape_attr_internal(shapeattr.FillImageBytes, context.get_bin_data(value))
            else:
                # Ignore other attributes.
                pass

    @staticmethod
    def read_wrap(shape: ShapeBase, reader: NrxXmlReader) -> None:
        # alexnosk Part of WORDSNET-8783 Fix: Do not set default wrap type,
        # instead default value will be taken from inherited defaults.

        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "type":
                # alexnosk Part of WORDSNET-8783 Fix: if wrap type is inline
                # and wrap type is already set in direct attributes - leave attribute unchanged.
                wrap_type = vmlenum.vml_to_wrap_type(value)
                if shape.shape_pr.contains(shapeattr.WrapType) and shape.wrap_type == WrapType.Inline:
                    pass
                else:
                    shape.set_shape_attr_internal(shapeattr.WrapType, wrap_type)
            elif name == "side":
                shape.set_shape_attr_internal(shapeattr.WrapSide, vmlenum.vml_to_wrap_side(value))
            elif name == "anchorx" or name == "anchory":
                # RK These settings seem to duplicate mso-horizontal-position-relative
                # and mso-vertical-position-relative, yet they sometimes contradict them.
                # I think it is safer to ignore these values.
                pass
            else:
                # Ignore other attributes.
                pass

    @staticmethod
    def read_wrap_polygon(value: str) -> list[PathPoint]:
        number_regex = re.compile(r"-?\d+")
        numbers = list(number_regex.finditer(value))

        values = [numbers[i].group(0) for i in range(len(numbers))]

        wrap_polygon = []
        for i in range(len(values) // 2):
            wrap_polygon.append(PathPoint(
                VmlPathReader.parse_path_value(values[2 * i]),
                VmlPathReader.parse_path_value(values[2 * i + 1])))

        return wrap_polygon if len(wrap_polygon) != 0 else None

    @staticmethod
    def remove_null_entries(input: list[VmlNameValue]) -> list[VmlNameValue]:
        # First we should optimize the array, i.e. move all not null entries to the beginning of the array.
        new_index = 0
        for old_index in range(len(input)):
            if input[old_index] is not None:
                input[new_index] = input[old_index]
                new_index += 1

        # Now just copy array from 0 to newIndex position to another array.
        output = [None] * new_index
        for i in range(len(output)):
            output[i] = input[i]

        return output

    @staticmethod
    def resolve_fill_sources(context: IVmlShapeReaderContext) -> None:

        fill_sources = context.xml_reader.fill_source_map
        if len(fill_sources) == 0:
            return

        processed_shapes: list[ShapeBase] = []

        for shape in fill_sources.keys():
            if VmlShapeReader.process_fill_source(context, shape, fill_sources[shape]):
                processed_shapes.append(shape)

        for shape in processed_shapes:
            fill_sources.pop(shape, None)

        processed_shapes.clear()

    @staticmethod
    def set_adjustments(shape: ShapeBase, adjustments: str) -> None:
        if not stringutil.has_chars(adjustments):
            return

        values = adjustments.split(',')

        for i in range(len(values)):
            value = values[i]

            if value != "":
                shape.set_shape_attr_internal(shapeattr.GeometryAdjust1 + i, formatterpal.parse_int(value))

    @staticmethod
    def set_connect_angles(shape: ShapeBase, value: str) -> None:
        values = value.split(',')
        connect_angles = [0] * len(values)

        for i in range(len(values)):
            connect_angles[i] = VmlShapeReader.read_degrees(values[i])

        shape.set_shape_attr_internal(shapeattr.GeometryConnectAngles, connect_angles)

    @staticmethod
    def set_connect_locs(shape: ShapeBase, value: str) -> None:
        split_pattern = "|".join(re.escape(c) for c in VmlShapeReader.__connect_locs_split_chars)
        values = re.split(split_pattern, value)
        connect_locs = [None] * (len(values) // 2)

        for i in range(len(values) // 2):
            connect_locs[i] = PathPoint(
                VmlPathReader.parse_path_value(values[2 * i]),
                VmlPathReader.parse_path_value(values[2 * i + 1]))

        shape.set_shape_attr_internal(shapeattr.GeometryConnectLocs, connect_locs)

    @staticmethod
    def set_identifier_attr_safe(shape: ShapeBase, shapeAttr: int, id: str) -> None:
        value = nrxxmlutil.try_parse_id(id)

        if (value == -2147483648) or (
                shapeAttr == shapeattr.ShapeType
                and shapetypelibrary.get_shape_type_xml(ShapeType(value)) is None):
            return

        shape.set_shape_attr_internal(shapeAttr, value)

    @staticmethod
    def set_inset(shape: ShapeBase, inset: str) -> None:
        values = inset.split(',')

        index = 0
        max_index = len(values) - 1

        for attr in range(shapeattr.TextboxLeft, shapeattr.TextboxBottom + 1):
            VmlShapeReader.set_inset_attribute(shape, attr, values[index])

            index += 1

            if index > max_index:
                return

    @staticmethod
    def set_inset_attribute(shape: ShapeBase, shapeAttr: int, value: str) -> None:
        quantity = VmlQuantity(value)
        if not quantity.is_distance:
            return

        # VmlQuantity uses points as default units when units are not specified, but inset margins expect EMUs
        # as default units. So, use VmlQuantity to perform the necessary conversions only if units are specified
        # in 'value'.
        if quantity.is_without_units:
            margin = mathutil.double_to_int(formatterpal.parse_double(value))
        else:
            margin = quantity.distance_to_emus()

        shape.set_shape_attr_internal(shapeAttr, margin)

    @staticmethod
    def set_path(shape: ShapeBase, path: str) -> None:
        if not stringutil.has_chars(path):
            return

        path_reader = VmlPathReader(path)
        shape.set_shape_attr_internal(shapeattr.GeometrySegmentInfo, path_reader.path_infos)
        shape.set_shape_attr_internal(shapeattr.GeometryVertices, path_reader.points)

    @staticmethod
    def set_points(shape: ShapeBase, value: str) -> None:
        if not stringutil.has_chars(value):
            return

        values = VmlShapeReaderBase.vml_to_quantity_array(value)

        # Build an array of points and store in the model.
        points = [None] * (len(values) // 2)
        for i in range(len(points)):
            points[i] = PathPoint(
                values[2 * i].distance_to_path_value(),
                values[2 * i + 1].distance_to_path_value())
        shape.set_shape_attr_internal(shapeattr.GeometryVertices, points)

        # Build an array of path infos and store in the model.
        # This seems to be how MS Word does it for DOC files.
        path_infos = [None] * (len(points) * 2 + 1)
        path_infos[0] = PathInfo(PathType.MoveTo, 0)
        for i in range(1, len(path_infos) - 1):
            if mathutil.is_odd(i):
                path_infos[i] = PathInfo(PathType.EscapeAutoLine, 0)
            else:
                path_infos[i] = PathInfo(PathType.LineTo, 1)
        path_infos[len(path_infos) - 1] = PathInfo(PathType.End, 0)
        shape.set_shape_attr_internal(shapeattr.GeometrySegmentInfo, path_infos)

    @staticmethod
    def set_shape_type(shape: ShapeBase, type: str) -> None:
        # WORDSNET-14341 It seems, MS Word recognizes "#imageNN" in type string as custom shape type.
        if type.startswith("#image"):
            shape.set_shape_attr_internal(shapeattr.ShapeType, ShapeType.CustomShape)
        else:
            VmlShapeReader.set_identifier_attr_safe(shape, shapeattr.ShapeType, type)

    @staticmethod
    def set_stroke_weight(shape: ShapeBase, value: str) -> None:
        # WORDSNET-10198 According to the specification if units are not specified value is in Emus.
        # VmlQuantity supposes that value without units are in point. Fixed by checking units.
        quantity = VmlQuantity(value)
        # DistanceToPoints returns source number if there are no units.
        if quantity.is_without_units:
            shape.set_shape_attr_internal(shapeattr.LineWidth,
                                          mathutil.cast_double_to_int(quantity.distance_to_points()))
        else:
            VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.LineWidth, quantity)

    @staticmethod
    def set_texbox_rect(shape: ShapeBase, value: str) -> None:
        rect_strings = value.split(';')
        rects = [None] * len(rect_strings)

        for i in range(len(rects)):
            values = rect_strings[i].split(',')
            rect = PathRectangle()
            if len(values) == 4:
                rect.Left = VmlPathReader.parse_path_value(values[0])
                rect.Top = VmlPathReader.parse_path_value(values[1])
                rect.Right = VmlPathReader.parse_path_value(values[2])
                rect.Bottom = VmlPathReader.parse_path_value(values[3])
            rects[i] = rect

        shape.set_shape_attr_internal(shapeattr.GeometryPathTextBoxRects, rects)

    @staticmethod
    def validate_shape_type(shapePr: ShapePr) -> None:

        shape_type = shapePr[shapeattr.ShapeType]
        expected_shape_pr = None

        if shape_type is not None:
            expected_shape_pr = shapetypelibrary.get_shape_type_pr(ShapeType(shape_type))

        if expected_shape_pr is None:
            return

        expected_vertices = expected_shape_pr.fetch_attr(shapeattr.GeometryVertices)
        cur_vertices = shapePr.fetch_attr(shapeattr.GeometryVertices)

        expected_handles = expected_shape_pr.fetch_attr(shapeattr.GeometryHandles)
        cur_handles = shapePr.fetch_attr(shapeattr.GeometryHandles)

        # WORDSNET-15308 Remove shape type to avoid loading it from predefined types file.
        # It is necessary when properties of the detected shape type do not match the real
        # properties of the shape type specified in the input stream. The comparison is fluent
        # (just compare vertices count). Removing the "ShapeAttr.ShapeType" attribute shows that
        # the shape type from the template can not be found and its properties will be merged
        # with the shape properties. WORDSNET-26377 see Test26377 for more cases.
        if ((expected_vertices is None and cur_vertices is not None)
                or (expected_handles is not None and cur_handles is None)):
            shapePr.remove(shapeattr.ShapeType)
        if expected_vertices is not None and cur_vertices is not None:
            if len(expected_vertices) != len(cur_vertices):
                shapePr.remove(shapeattr.ShapeType)

    @staticmethod
    def vml_to_name_value_array(style: str) -> list[VmlNameValue]:
        props = style.split(';')

        name_values = [None] * len(props)

        for i in range(len(props)):
            name_values[i] = VmlNameValue.from_string(props[i])

        # WORDSNET-10921 There was an empty entry in the props array.
        # WORDSNET-13610 In props array there is invalid data.
        # In both cases the final nameValues array can contain null entries, so remove them.
        return VmlShapeReader.remove_null_entries(name_values)