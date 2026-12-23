from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.core.shadowtypecore import ShadowTypeCore
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ShadowTypeCore = _lazy_import(globals(), 'ShadowTypeCore', 'aspose.words_foss.model.drawing.core.shadowtypecore', 'ShadowTypeCore')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


class VmlShadowWriter:
    def __init__(self, builder: NrxXmlBuilder, context: IVmlShapeWriterContext) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__context: IVmlShapeWriterContext = context
        self.__attr_count: int = 0
        self.__shadow_type: str = None
        self.__shadow_color: str = None
        self.__shadow_highlight: str = None
        self.__shadow_opacity: str = None
        self.__shadow_offset_x: str = None
        self.__shadow_offset_y: str = None
        self.__shadow_second_offset_x: str = None
        self.__shadow_second_offset_y: str = None
        self.__shadow_scale_x_to_x: str = None
        self.__shadow_scale_y_to_x: str = None
        self.__shadow_scale_x_to_y: str = None
        self.__shadow_scale_y_to_y: str = None
        self.__shadow_perspective_x: str = None
        self.__shadow_perspective_y: str = None
        self.__shadow_origin_x: str = None
        self.__shadow_origin_y: str = None
        self.__shadow_on: str = None
        self.__shadow_obscured: str = None

    def add_attribute(self, key: int, value: object) -> None:
        # Determine if the added attribute is written inside 'v:shadow' element.
        # This is done to avoid writing of the empty 'v:shadow' declaration.
        if not (isinstance(value, bool) and not value):
            self.__attr_count += 1

        if key == shapeattr.ShadowColor:
            self.__shadow_color = self.__context.color_to_vml(value)
        elif key == shapeattr.ShadowHighlight:
            self.__shadow_highlight = self.__context.color_to_vml(value)
        elif key == shapeattr.ShadowObscured:
            self.__shadow_obscured = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.ShadowOffsetX:
            self.__shadow_offset_x = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.ShadowOffsetY:
            self.__shadow_offset_y = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.ShadowOn:
            self.__shadow_on = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.ShadowOpacity:
            self.__shadow_opacity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowOriginX:
            self.__shadow_origin_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowOriginY:
            self.__shadow_origin_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowPerspectiveX:
            self.__shadow_perspective_x = vmlutil.perspective_to_vml(int(value))
        elif key == shapeattr.ShadowPerspectiveY:
            self.__shadow_perspective_y = vmlutil.perspective_to_vml(int(value))
        elif key == shapeattr.ShadowScaleXtoX:
            self.__shadow_scale_x_to_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowScaleXtoY:
            self.__shadow_scale_x_to_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowScaleYtoX:
            self.__shadow_scale_y_to_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowScaleYtoY:
            self.__shadow_scale_y_to_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ShadowSecondOffsetX:
            self.__shadow_second_offset_x = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.ShadowSecondOffsetY:
            self.__shadow_second_offset_y = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.ShadowType:
            self.__shadow_type = vmlenum.shadow_type_to_vml(ShadowTypeCore(value))
        # The ext, colour-ext and weight keys are written nowhere and leave the
        # state as it is, as C# does through its empty cases and `default: return`.

    @staticmethod
    def append_if_has_chars(sb: StringBuilder, value: str) -> bool:
        if stringutil.has_chars(value):
            sb.append(value)
            return True
        else:
            return False

    def shadow_matrix_to_vml(self) -> str:
        sb = StringBuilder()

        has_value = False

        has_value |= VmlShadowWriter.append_if_has_chars(sb, self.__shadow_scale_x_to_x)
        sb.append(',')
        has_value |= VmlShadowWriter.append_if_has_chars(sb, self.__shadow_scale_y_to_x)
        sb.append(',')
        has_value |= VmlShadowWriter.append_if_has_chars(sb, self.__shadow_scale_x_to_y)
        sb.append(',')
        has_value |= VmlShadowWriter.append_if_has_chars(sb, self.__shadow_scale_y_to_y)
        sb.append(',')
        has_value |= VmlShadowWriter.append_if_has_chars(sb, self.__shadow_perspective_x)
        sb.append(',')
        has_value |= VmlShadowWriter.append_if_has_chars(sb, self.__shadow_perspective_y)

        # There are 6 elements in the matrix, but MS Word seems to trim commas at the end,
        # so there could be only 4 elements left. Trimming matches MS Word more.
        return sb.to_string().rstrip(',') if has_value else None

    def write(self) -> None:
        if self.__attr_count <= 0:
            return

        self.__builder.start_element("v:shadow")

        self.__builder.write_attribute("on", self.__shadow_on)
        self.__builder.write_attribute("type", self.__shadow_type)
        self.__builder.write_attribute("color", self.__shadow_color)
        self.__builder.write_attribute("color2", self.__shadow_highlight)
        self.__builder.write_attribute("opacity", self.__shadow_opacity)
        self.__builder.write_set("origin", self.__shadow_origin_x, self.__shadow_origin_y)
        self.__builder.write_set("offset", self.__shadow_offset_x, self.__shadow_offset_y)
        self.__builder.write_set("offset2", self.__shadow_second_offset_x, self.__shadow_second_offset_y)
        self.__builder.write_attribute("matrix", self.shadow_matrix_to_vml())
        self.__builder.write_attribute("obscured", self.__shadow_obscured)

        self.__builder.end_element()  # v:shadow