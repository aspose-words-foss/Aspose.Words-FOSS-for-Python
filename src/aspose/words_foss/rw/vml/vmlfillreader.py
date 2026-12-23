from __future__ import annotations
from aspose.words_foss.rw.vml.vmlshapereaderbase import VmlShapeReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlcolor
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.model.drawing.core.gradienttype import GradientType
    from aspose.words_foss.rw.nrx.reader.ivmlshapereadercontext import IVmlShapeReaderContext
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.vml.vmlquantity import VmlQuantity
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlcolor = _lazy_import(globals(), 'vmlcolor', 'aspose.words_foss.rw.vml', 'vmlcolor')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientColor = _lazy_import(globals(), 'GradientColor', 'aspose.words_foss.model.drawing.core.gradientcolor', 'GradientColor')
    GradientType = _lazy_import(globals(), 'GradientType', 'aspose.words_foss.model.drawing.core.gradienttype', 'GradientType')
    VmlQuantity = _lazy_import(globals(), 'VmlQuantity', 'aspose.words_foss.rw.vml.vmlquantity', 'VmlQuantity')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class VmlFillReader(VmlShapeReaderBase):
    @staticmethod
    def read_fill(shape: ShapeBase, context: IVmlShapeReaderContext) -> None:
        reader = context.xml_reader

        check_gradient = False

        while reader.move_to_next_attribute():
            value = reader.value
            local_name = reader.local_name

            if local_name in ("id", "src"):  # r:id DOCX. / WordML.
                # WORDSNET-22742 Some bindings are unavailable at the time the markup is parsed.
                # So memorize the fill source for deferred binding.
                context.xml_reader.fill_source_map[shape] = value
            elif local_name == "title":  # o:title
                if not shape.shape_pr.contains(shapeattr.FillBlipName):
                    shape.set_shape_attr_internal(shapeattr.FillBlipName, value)
            elif local_name == "opacity":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.FillOpacity, value)
            elif local_name == "color":
                # WORDSNET-11137 Seems, MS Word reads this attribute, but does not write this again to fill element upon resaving.
                # Instead, it overrides 'fillcolor' attribute with this color.
                shape.set_shape_attr_internal(shapeattr.FillColor, vmlcolor.vml_to_color(value))
            elif local_name == "color2":
                shape.set_shape_attr_internal(shapeattr.FillBackColor, vmlcolor.vml_to_color(value))

                base_color = vmlcolor.get_base_color(value)
                if base_color is not None:
                    shape.set_shape_attr_internal(shapeattr.FillBackColorExt, base_color)
                color_modifier = vmlcolor.get_color_modifier(value)
                if color_modifier != 0:
                    shape.set_shape_attr_internal(shapeattr.FillBackColorExtMod, color_modifier)
            elif local_name == "opacity2":  # o:opacity2
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.FillBackOpacity, value)
            elif local_name == "aspect":
                shape.set_shape_attr_internal(shapeattr.FillDimensionType, vmlenum.vml_to_dz_type(value))
            elif local_name == "origin":
                VmlShapeReaderBase.set_2_d_fixed(shape, shapeattr.FillOriginX, shapeattr.FillOriginY, value)
            elif local_name == "position":
                VmlShapeReaderBase.set_2_d_fixed(shape, shapeattr.FillShapeOriginX, shapeattr.FillShapeOriginY, value)
            elif local_name == "size":
                # v:fill[size] Seen only as size="0,0" in TestFillStyle ms.wml(542)
                # and that didn't correspond to any attribute. Need to check. Ignored now.
                pass
            elif local_name == "recolor":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.FillRecolorAsPicture, value)
            elif local_name == "rotate":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.FillUseShapeAnchor, value)
            elif local_name == "angle":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.FillAngle, value)
            elif local_name == "colors":
                gradient_colors_value = VmlFillReader.vml_to_gradient_colors(value)
                # VmlToGradientColors can return null, do not set ShapeAttr in this case for stability.
                if gradient_colors_value is not None:
                    shape.set_shape_attr_internal(shapeattr.FillShadeColors, gradient_colors_value)
            elif local_name == "focusposition":
                VmlShapeReaderBase.set_2_d_fixed(shape, shapeattr.FillToLeft, shapeattr.FillToTop, value)
                VmlShapeReaderBase.set_2_d_fixed(shape, shapeattr.FillToRight, shapeattr.FillToBottom, value)
            elif local_name == "focussize":
                # Have not seen 'focussize' taking values other than empty string. Hence, ignored.
                pass
            elif local_name == "method":
                if value == "linear sigma":
                    shape.set_shape_attr_internal(shapeattr.FillShadeType, vmlenum.LinearSigmaGradient)
                else:
                    shape.set_shape_attr_internal(shapeattr.FillShadeType, GradientType.None_)
            elif local_name == "focus":
                VmlShapeReaderBase.set_percent_attribute(shape, shapeattr.FillFocus, value)
            elif local_name == "type":
                shape.set_shape_attr_internal(shapeattr.FillType, vmlenum.vml_to_fill_type(value))

                if value == "gradientRadial" or value == "gradient":
                    check_gradient = True
            elif local_name == "detectmouseclick":  # o:detectmouseclick
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.FillNoFillHitTest, value)
            elif local_name == "href":
                # Never seen. Ignored.
                reader.warn(
                    WarningType.DataLoss,
                    WarningSource.Shapes,
                    VmlShapeReaderBase.WarningMessageFormat.format(local_name),
                )
            elif local_name == "althref":
                # Never seen. Ignored.
                reader.warn(
                    WarningType.DataLoss,
                    WarningSource.Shapes,
                    VmlShapeReaderBase.WarningMessageFormat.format(local_name),
                )
            elif local_name == "on":
                shape.set_shape_attr_internal(shapeattr.Filled, reader.value_as_bool)
            else:
                reader.warn(
                    WarningType.MinorFormattingLoss,
                    WarningSource.Shapes,
                    VmlShapeReaderBase.WarningMessageFormat.format(local_name),
                )

        # Read 'o:fill' child element, if exists, to check if the FillType is ShadeCenter.

        if check_gradient:
            while reader.read_child("fill"):  # v:fill
                # andrnosk: WORDSNET-4164 Check 'o:fill' element to get the FillType
                # which overrides the value of the type attribute in the parent fill element.
                gradient_type = reader.read_attribute("type", "")
                if gradient_type == "gradientCenter":
                    shape.set_shape_attr_internal(shapeattr.FillType, FillTypeCore.ShadeCenter)
                elif gradient_type == "gradientUnscaled":
                    shape.set_shape_attr_internal(shapeattr.FillType, FillTypeCore.ShadeUnscale)

    @staticmethod
    def vml_to_gradient_colors(value: str) -> list[GradientColor]:
        # WORDSNET-266817 Removes the description of an empty trailing gradient. MS Word ignores such values.
        start_color_pairs = (
            value[:-1].split(";")
            if stringutil.has_chars(value) and value.endswith(";")
            else value.split(";")
        )
        result = [None] * len(start_color_pairs)

        for i in range(len(start_color_pairs)):
            start_color = start_color_pairs[i].split(" ")
            start = VmlQuantity(start_color[0])

            if not start.is_fixed:
                return None

            gradient_color = GradientColor()
            gradient_color.Start = start.to_fixed()
            gradient_color.Color = vmlcolor.vml_to_color(start_color[1])

            result[i] = gradient_color

        return result