from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.textpathalignment import TextPathAlignment
    from aspose.words_foss.rw.vml.vmlbuilder import VmlBuilder
    from aspose.words_foss.rw.vml.vmlcssstylebuilder import VmlCssStyleBuilder
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    TextPathAlignment = _lazy_import(globals(), 'TextPathAlignment', 'aspose.words_foss.model.drawing.textpathalignment', 'TextPathAlignment')
    VmlBuilder = _lazy_import(globals(), 'VmlBuilder', 'aspose.words_foss.rw.vml.vmlbuilder', 'VmlBuilder')
    VmlCssStyleBuilder = _lazy_import(globals(), 'VmlCssStyleBuilder', 'aspose.words_foss.rw.vml.vmlcssstylebuilder', 'VmlCssStyleBuilder')


class VmlGeoTextWriter:
    def __init__(self, builder: NrxXmlBuilder) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__vml_builder: VmlBuilder = VmlBuilder(builder)
        self.__attr_count: int = 0
        self.__on: object = None
        self.__fit_shape: str | None = None
        self.__trim: str | None = None
        self.__fit_path: str | None = None
        self.__x_scale: str | None = None
        self.__string: str | None = None
        self.__font_family: str | None = None
        self.__font_size: str | None = None
        self.__font_weight: str | None = None
        self.__font_style: str | None = None
        self.__font_variant: str | None = None
        self.__v_text_align: str | None = None
        self.__v_text_spacing: str | None = None
        self.__v_text_reverse: str | None = None
        self.__v_rotate_letters: str | None = None
        self.__v_text_kern: str | None = None
        self.__v_text_spacing_mode: str | None = None
        self.__v_same_letter_heights: str | None = None
        self.__mso_text_shadow: str | None = None
        self.__text_decoration: str | None = None

    def add_attribute(self, key: int, value: object) -> None:
        self.__attr_count += 1

        if key == shapeattr.GeoTextOn:
            self.__on = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextStretch:
            self.__fit_shape = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextShrinkFit:
            self.__trim = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextBestFit:
            self.__fit_path = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextDxMeasure:
            self.__x_scale = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextText:
            # WORDSNET-9375 According to MSW behavior, we should use LF instead of CRLF.
            self.__string = value.replace("\r\n", "\n")
        elif key == shapeattr.GeoTextFont:
            self.__font_family = value
        elif key == shapeattr.GeoTextSize:
            self.__font_size = vmlutil.fixed_to_vml(int(value)) + "pt"
        elif key == shapeattr.GeoTextItalic:
            if bool(value):
                self.__font_style = "italic"
        elif key == shapeattr.GeoTextBold:
            if bool(value):
                self.__font_weight = "bold"
        elif key == shapeattr.GeoTextSmallCaps:
            if bool(value):
                self.__font_variant = "small-caps"
        elif key == shapeattr.GeoTextUnderline:
            if bool(value):
                self.__text_decoration = "underline"
        elif key == shapeattr.GeoTextStrikeThrough:
            if bool(value):
                self.__text_decoration = "line-through"
        elif key == shapeattr.GeoTextShadow:
            if bool(value):
                self.__mso_text_shadow = "auto"
        elif key == shapeattr.GeoTextAlign:
            self.__v_text_align = vmlenum.text_path_alignment_to_vml(
                TextPathAlignment(value)
            )
        elif key == shapeattr.GeoTextTight:
            if bool(value):
                self.__v_text_spacing_mode = "tightening"
        elif key == shapeattr.GeoTextSpacing:
            self.__v_text_spacing = vmlutil.fixed_to_vml(int(value))
        elif key == shapeattr.GeoTextKerning:
            self.__v_text_kern = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextReverseRows:
            self.__v_text_reverse = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextNormalize:
            self.__v_same_letter_heights = vmlutil.bool_to_vml(value)
        elif key == shapeattr.GeoTextVertical:
            self.__v_rotate_letters = vmlutil.bool_to_vml(value)

    def write(self) -> None:
        if self.__attr_count > 0:
            self.__builder.start_element("v:textpath")

            self.__vml_builder.write_vml_attribute_if_not_default("on", self.__on, "t")

            style = VmlCssStyleBuilder()

            # Do not write if we don't have the value because on Java it might appear as "null".
            if stringutil.has_chars(self.__font_family):
                style.add_font_family(self.__font_family)

            style.add("font-size", self.__font_size)
            style.add("font-weight", self.__font_weight)
            style.add("font-style", self.__font_style)
            style.add("font-variant", self.__font_variant)
            style.add("v-text-align", self.__v_text_align)
            style.add("v-rotate-letters", self.__v_rotate_letters)
            style.add("v-same-letter-heights", self.__v_same_letter_heights)
            style.add("v-text-kern", self.__v_text_kern)
            style.add("v-text-reverse", self.__v_text_reverse)
            style.add("v-text-spacing", self.__v_text_spacing)
            style.add("v-text-spacing-mode", self.__v_text_spacing_mode)
            style.add("mso-text-shadow", self.__mso_text_shadow)
            style.add("text-decoration", self.__text_decoration)
            self.__builder.write_attribute("style", style.to_css())

            self.__vml_builder.write_vml_attribute_if_not_default("fitshape", self.__fit_shape, "t")
            self.__vml_builder.write_vml_attribute("trim", self.__trim)
            self.__vml_builder.write_vml_attribute("fitpath", self.__fit_path)
            self.__vml_builder.write_vml_attribute("xscale", self.__x_scale)
            self.__vml_builder.write_vml_attribute("string", self.__string)

            self.__builder.end_element()  # v:textpath