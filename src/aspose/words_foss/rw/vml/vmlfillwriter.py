from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapetype
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.model.drawing.core import filltypecore
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.filldimensiontype import FillDimensionType
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapetype = _lazy_import(globals(), 'shapetype', 'aspose.words_foss.model.drawing', 'shapetype')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    filltypecore = _lazy_import(globals(), 'filltypecore', 'aspose.words_foss.model.drawing.core', 'filltypecore')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FillDimensionType = _lazy_import(globals(), 'FillDimensionType', 'aspose.words_foss.model.drawing.core.filldimensiontype', 'FillDimensionType')


class VmlFillWriter:
    def __init__(self, shape: ShapeBase, builder: NrxXmlBuilder, context: IVmlShapeWriterContext) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__shape: ShapeBase = shape
        self.__context: IVmlShapeWriterContext = context
        self.__attr_count: int = 0
        self.__image_bytes: list[int] = None
        self.__image_name: str = None
        self.__is_gradient_centered: bool = False
        self.__is_gradient_unscaled: bool = False
        self.__fill_type: str = None
        self.__fill_color: str = None
        self.__base_color: str = None
        self.__modifier: str = None
        self.__back_base_color: str = None
        self.__back_modifier: str = None
        self.__fill_opacity: str = None
        self.__fill_back_color: str = None
        self.__fill_back_opacity: str = None
        self.__fill_blip_name: str = None
        self.__fill_angle: str = None
        self.__fill_focus: str = None
        self.__fill_to_left: str = None
        self.__fill_to_top: str = None
        self.__fill_dimension_type: str = None
        self.__fill_shade_colors: str = None
        self.__fill_origin_x: str = None
        self.__fill_origin_y: str = None
        self.__fill_shape_origin_x: str = None
        self.__fill_shape_origin_y: str = None
        self.__fill_shade_type: str = None
        self.__fill_recolor_as_picture: str = None
        self.__fill_use_shape_anchor: str = None
        self.__filled: str = None
        self.__fill_no_fill_hit_test: str = None

    def add_attribute(self, key: int, value: object) -> None:
        self.__attr_count += 1

        if key == shapeattr.FillAngle:
            self.__fill_angle = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillBackColor:
            self.__fill_back_color = self.__context.color_to_vml(value)
        elif key == shapeattr.FillBackColorExt:
            self.__back_base_color = vmlutil.vml_base_color(value)
        elif key == shapeattr.FillBackColorExtCMY:
            pass
        elif key == shapeattr.FillBackColorExtK:
            pass
        elif key == shapeattr.FillBackColorExtMod:
            self.__back_modifier = vmlutil.vml_modifier(value)
        elif key == shapeattr.FillBackOpacity:
            self.__fill_back_opacity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillBlipName:
            self.__fill_blip_name = value
        elif key == shapeattr.FillBlipNameFlags:
            pass
        elif key == shapeattr.FillColor:
            self.__fill_color = self.__context.color_to_vml(value)
            self.__attr_count -= 1
        elif key == shapeattr.FillColorExt:
            self.__base_color = vmlutil.vml_base_color(value)
            self.__attr_count -= 1
        elif key == shapeattr.FillColorExtCMY:
            self.__attr_count -= 1
        elif key == shapeattr.FillColorExtK:
            self.__attr_count -= 1
        elif key == shapeattr.FillColorExtMod:
            self.__modifier = vmlutil.vml_modifier(value)
        elif key == shapeattr.FillCrMod:
            pass
        elif key == shapeattr.FillDimensionType:
            self.__fill_dimension_type = vmlenum.dz_type_to_vml(FillDimensionType(value))
        elif key == shapeattr.Filled:
            self.__filled = vmlutil.bool_to_vml(value)
            self.__attr_count -= 1
        elif key == shapeattr.FillFocus:
            self.__fill_focus = vmlutil.percents_to_vml(int(value))
        elif key == shapeattr.FillHitTest:
            # Ignored.
            self.__attr_count -= 1
        elif key == shapeattr.FillImageBytes:
            self.__image_bytes = value
        elif key == shapeattr.FillNoFillHitTest:
            self.__fill_no_fill_hit_test = vmlutil.bool_to_vml(value)
        elif key == shapeattr.FillOpacity:
            self.__fill_opacity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillOriginX:
            self.__fill_origin_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillOriginY:
            self.__fill_origin_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillPresetTexture:
            pass
        elif key == shapeattr.FillRecolorAsPicture:
            if value:
                self.__fill_recolor_as_picture = vmlutil.bool_to_vml(value)
            else:
                self.__attr_count -= 1
        elif key == shapeattr.FillRectBottom:
            # Ignored.
            pass
        elif key == shapeattr.FillRectLeft:
            # Ignored.
            pass
        elif key == shapeattr.FillRectRight:
            # Ignored.
            pass
        elif key == shapeattr.FillRectTop:
            # Ignored.
            pass
        elif key == shapeattr.FillShadeColors:
            self.__fill_shade_colors = vmlutil.colors_to_vml(value, self.__context)
        elif key == shapeattr.FillShadeType:
            if int(value) == int(vmlenum.LinearSigmaGradient):
                self.__fill_shade_type = "linear sigma"
            else:
                self.__fill_shade_type = "none"
        elif key == shapeattr.FillShape:
            # Ignored.
            self.__attr_count -= 1
        elif key == shapeattr.FillShapeOriginX:
            self.__fill_shape_origin_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillShapeOriginY:
            self.__fill_shape_origin_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.FillToBottom:
            # Ignored.
            pass
        elif key == shapeattr.FillToLeft:
            self.__fill_to_left = vmlutil.fixed_to_vml(int(value), False)
        elif key == shapeattr.FillToRight:
            # Ignored.
            pass
        elif key == shapeattr.FillToTop:
            self.__fill_to_top = vmlutil.fixed_to_vml(int(value), False)
        elif key == shapeattr.FillType:
            fill_type_core = filltypecore.FillTypeCore(value)
            self.__fill_type = vmlenum.fill_type_to_vml(fill_type_core)

            # andrnosk: WORDSNET-4164 Need to check 'o:fill' Gradient type if 'v:fill' type is ShadeCenter or ShadeUnscale.
            if fill_type_core == filltypecore.FillTypeCore.ShadeCenter:
                self.__is_gradient_centered = True
            elif fill_type_core == filltypecore.FillTypeCore.ShadeUnscale:
                self.__is_gradient_unscaled = True
        elif key == shapeattr.FillUseRect:
            # Ignored.
            self.__attr_count -= 1
        elif key == shapeattr.FillUseShapeAnchor:
            if value:
                self.__fill_use_shape_anchor = vmlutil.bool_to_vml(value)
            else:
                self.__attr_count -= 1
        elif key == shapeattr.FillWidth:
            pass
        elif key == shapeattr.FillHeight:
            pass
        else:
            return

    @property
    def image_bytes(self) -> list[int]:
        return self.__image_bytes

    @property
    def image_name(self) -> str:
        return self.__image_name

    @image_name.setter
    def image_name(self, value: str) -> None:
        self.__image_name = value

    def write(self) -> None:
        if self.__attr_count <= 0:
            return

        self.__builder.start_element("v:fill")
        self.__builder.write_attribute(self.__context.image_src_attribute_name, self.__image_name)

        # If fill has image, the "o:title" attribute should be written
        if self.__image_name is not None:
            self.__builder.write_attribute_string("o:title", self.__fill_blip_name)

        self.__builder.write_attribute("opacity", self.__fill_opacity)

        self.write_fill_color_attributes("color2", self.__fill_back_color, self.__back_base_color, self.__back_modifier)

        # TODO 1 Implement fill CMYK backcolor
        # ShapeAttr.FillBackColorExtCMY:
        # ShapeAttr.FillBackColorExtK:

        # Not sure where to get data for 'size' attribute.
        self.__builder.write_attribute("o:opacity2", self.__fill_back_opacity)
        self.__builder.write_attribute("aspect", self.__fill_dimension_type)
        self.__builder.write_set("origin", self.__fill_origin_x, self.__fill_origin_y)
        self.__builder.write_set("position", self.__fill_shape_origin_x, self.__fill_shape_origin_y)
        self.__builder.write_attribute("recolor", self.__fill_recolor_as_picture)
        self.__builder.write_attribute("rotate", self.__fill_use_shape_anchor)
        self.__builder.write_attribute("angle", self.__fill_angle)
        self.__builder.write_attribute("colors", self.__fill_shade_colors)

        if (self.__fill_to_left is not None) or (self.__fill_to_top is not None):
            self.__builder.write_set("focusposition", self.__fill_to_left, self.__fill_to_top)
            # Have not seen focussize taking value other than empty string.
            self.__builder.write_attribute_string("focussize", "")

        self.__builder.write_attribute("method", self.__fill_shade_type)
        self.__builder.write_attribute("focus", self.__fill_focus)
        self.__builder.write_attribute("type", self.__fill_type)
        self.__builder.write_attribute("o:detectmouseclick", self.__fill_no_fill_hit_test)

        # andrnosk: WORDSNET-4146 Write 'o:fill' attribute according to FillType.
        if self.__is_gradient_centered or self.__is_gradient_unscaled:
            self.__builder.write_element_with_attributes(
                "o:fill",
                "v:ext", "view",
                "type", "gradientCenter" if self.__is_gradient_centered else "gradientUnscaled")

        self.__builder.end_element()  # v:fill

    def write_attributes(self) -> None:
        if self.__shape.shape_type != shapetype.ShapeType.Line:
            self.__builder.write_attribute("filled", self.__filled)

        self.write_fill_color_attributes("fillcolor", self.__fill_color, self.__base_color, self.__modifier)

        # TODO 1 Implement fillcolor CMYK.
        # ShapeAttr.FillColorExtCMY:
        # ShapeAttr.FillColorExtK:

    def write_fill_color_attributes(self, attributeName: str, fillColor: str, baseColor: str, modifier: str) -> None:
        if stringutil.has_chars(baseColor) and stringutil.has_chars(modifier):
            fill_color_str = "{} [{} {}]".format(
                "" if fillColor is None else fillColor,
                "" if self.__base_color is None else self.__base_color,
                "" if self.__modifier is None else self.__modifier)
        else:
            fill_color_str = fillColor
        self.__builder.write_attribute(attributeName, fill_color_str)