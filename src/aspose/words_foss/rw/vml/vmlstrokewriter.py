from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class VmlStrokeWriter:
    def __init__(self, builder: NrxXmlBuilder, context: IVmlShapeWriterContext) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__context: IVmlShapeWriterContext = context
        self.__attr_count: int = 0
        self.__image_bytes: list[int] = None
        self.__image_name: str = None
        self.__line_color: str = None
        self.__line_opacity: str = None
        self.__line_back_color: str = None
        self.__line_fill_type: str = None
        self.__line_fill_blip_name: str = None
        self.__line_width: str = None
        self.__line_style: str = None
        self.__line_dashing: str = None
        self.__line_start_arrow: str = None
        self.__line_end_arrow: str = None
        self.__line_start_arrow_width: str = None
        self.__line_start_arrow_length: str = None
        self.__line_end_arrow_width: str = None
        self.__line_end_arrow_length: str = None
        self.__line_join_style: str = None
        self.__line_end_cap_style: str = None
        self.__line_inset_pen: str = None
        self.__line_on: str = None
        self.__line_base_color: str = None
        self.__line_modifier: str = None
        self.__line_back_base_color: str = None
        self.__line_back_modifier: str = None

    def add_attribute(self, key: int, value: object) -> None:
        self.__attr_count += 1

        if key == shapeattr.LineArrowHeadsOK:
            # This attribute is written in VmlGeoWriter
            self.__attr_count -= 1
        elif key == shapeattr.LineBackColor:
            self.__line_back_color = self.__context.color_to_vml(value)
        elif key == shapeattr.LineBackColorExt:
            self.__line_back_base_color = vmlutil.vml_base_color(value)
        elif key == shapeattr.LineBackColorExtMod:
            self.__line_back_modifier = vmlutil.vml_modifier(value)
        elif key in (shapeattr.LineBackColorExtK, shapeattr.LineBackColorExtCMY):
            # RK Until we support writing an attribute, we should not increment count,
            # otherwise an empty v:stroke element will be written.
            self.__attr_count -= 1
        elif key == shapeattr.LineColor:
            self.__line_color = self.__context.color_to_vml(value)
            self.__attr_count -= 1
        elif key == shapeattr.LineColorExt:
            self.__line_base_color = vmlutil.vml_base_color(value)
            self.__attr_count -= 1
        elif key == shapeattr.LineColorExtMod:
            self.__line_modifier = vmlutil.vml_modifier(value)
        elif key in (
            shapeattr.LineColorExtCMY,
            shapeattr.LineColorExtK,
            shapeattr.LineCrMod,
        ):
            # Not yet supported.
            self.__attr_count -= 1
        elif key == shapeattr.LineDashStyle:
            self.__line_dashing = vmlenum.dash_style_to_vml(value)
        elif key == shapeattr.LineDashData:
            # Not yet supported.
            self.__attr_count -= 1
        elif key == shapeattr.LineEndArrow:
            self.__line_end_arrow = vmlenum.arrow_type_to_vml(value)
        elif key == shapeattr.LineEndArrowLength:
            self.__line_end_arrow_length = vmlenum.arrow_length_to_vml(value)
        elif key == shapeattr.LineEndArrowWidth:
            self.__line_end_arrow_width = vmlenum.arrow_width_to_vml(value)
        elif key == shapeattr.LineEndCapStyle:
            self.__line_end_cap_style = vmlenum.end_cap_to_vml(value)
        elif key == shapeattr.LineFillBlipName:
            self.__line_fill_blip_name = value
        elif key in (
            shapeattr.LineFillBlipNameFlags,
            shapeattr.LineFillDimensionType,
            shapeattr.LineFillHeight,
            shapeattr.LineFillPresetTexture,
            shapeattr.LineFillShape,
        ):
            # Not written.
            self.__attr_count -= 1
        elif key == shapeattr.LineFillType:
            self.__line_fill_type = vmlenum.line_fill_type_to_vml(value)
        elif key in (shapeattr.LineFillWidth, shapeattr.LineHitTest):
            # Not written.
            self.__attr_count -= 1
        elif key == shapeattr.LineImageBytes:
            self.__image_bytes = value
        elif key == shapeattr.LineInsetPen:
            self.__line_inset_pen = vmlutil.bool_to_vml(value)
            self.__attr_count -= 1
        elif key == shapeattr.LineJoinStyle:
            self.__line_join_style = vmlenum.join_style_to_vml(value)
        elif key in (shapeattr.LineMiterLimit, shapeattr.LineNoLineDrawDash):
            # Not written.
            self.__attr_count -= 1
        elif key == shapeattr.LineOn:
            self.__line_on = vmlutil.bool_to_vml(value)
            self.__attr_count -= 1
        elif key == shapeattr.LineOpacity:
            self.__line_opacity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.LineRecolorFillAsPicture:
            # Not written.
            self.__attr_count -= 1
        elif key == shapeattr.LineStartArrow:
            self.__line_start_arrow = vmlenum.arrow_type_to_vml(value)
        elif key == shapeattr.LineStartArrowLength:
            self.__line_start_arrow_length = vmlenum.arrow_length_to_vml(value)
        elif key == shapeattr.LineStartArrowWidth:
            self.__line_start_arrow_width = vmlenum.arrow_width_to_vml(value)
        elif key == shapeattr.LineStyle:
            self.__line_style = vmlenum.shape_line_style_to_vml(value)
        elif key in (shapeattr.LineInsetPenOk, shapeattr.LineUseShapeAnchor):
            # Not written.
            self.__attr_count -= 1
        elif key == shapeattr.LineWidth:
            if value > 0:
                self.__line_width = vmlutil.emu_to_vml_points(value)
            self.__attr_count -= 1
        # default: do nothing

    @property
    def image_bytes(self) -> list[int]:
        return self.__image_bytes

    @property
    def image_name(self) -> str:
        return self.__image_name

    @image_name.setter
    def image_name(self, value: str) -> None:
        self.__image_name = value

    @property
    def line_join_style(self) -> str:
        return self.__line_join_style

    @line_join_style.setter
    def line_join_style(self, value: str) -> None:
        if not stringutil.has_chars(self.__line_join_style) and stringutil.has_chars(value):
            self.__attr_count += 1

        self.__line_join_style = value

    def write(self) -> None:
        if self.__attr_count <= 0:
            return

        self.__builder.start_element("v:stroke")

        self.__builder.write_attribute(self.__context.image_src_attribute_name, self.__image_name)

        if (self.__line_fill_blip_name is not None) or stringutil.has_chars(self.__image_name):
            self.__builder.write_attribute_string("o:title", self.__line_fill_blip_name)

        self.__builder.write_attribute("joinstyle", self.__line_join_style)
        self.__builder.write_attribute("dashstyle", self.__line_dashing)
        self.__builder.write_attribute("linestyle", self.__line_style)
        self.__builder.write_attribute("endcap", self.__line_end_cap_style)
        self.__builder.write_attribute("startarrow", self.__line_start_arrow)
        self.__builder.write_attribute("startarrowwidth", self.__line_start_arrow_width)
        self.__builder.write_attribute("startarrowlength", self.__line_start_arrow_length)
        self.__builder.write_attribute("endarrow", self.__line_end_arrow)
        self.__builder.write_attribute("endarrowwidth", self.__line_end_arrow_width)
        self.__builder.write_attribute("endarrowlength", self.__line_end_arrow_length)
        self.__builder.write_attribute("opacity", self.__line_opacity)

        line_back_color_str = self.__line_back_color
        if stringutil.has_chars(self.__line_back_base_color) and stringutil.has_chars(self.__line_back_modifier):
            line_back_color_str = (
                ("" if line_back_color_str is None else line_back_color_str)
                + " [{0} {1}]".format(self.__line_back_base_color, self.__line_back_modifier)
            )
        self.__builder.write_attribute("color2", line_back_color_str)

        # TODO 1 Implement stroke color2 CMYK.
        # ShapeAttr.LineBackColorExtCMY:
        # ShapeAttr.LineBackColorExtK:

        self.__builder.write_attribute("filltype", self.__line_fill_type)

        self.__builder.end_element()  # v:stroke

    def write_attributes(self) -> None:
        self.__builder.write_attribute("stroked", self.__line_on)

        line_color_str = self.__line_color
        if stringutil.has_chars(self.__line_base_color) and stringutil.has_chars(self.__line_modifier):
            line_color_str = (
                ("" if line_color_str is None else line_color_str)
                + " [{0} {1}]".format(self.__line_base_color, self.__line_modifier)
            )
        self.__builder.write_attribute("strokecolor", line_color_str)

        # TODO 1 Implement strokecolor CMYK.
        # ShapeAttr.LineColorExtCMY:
        # ShapeAttr.LineColorExtK:

        self.__builder.write_attribute("strokeweight", self.__line_width)
        self.__builder.write_attribute("insetpen", self.__line_inset_pen)