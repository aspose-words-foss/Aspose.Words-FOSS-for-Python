from __future__ import annotations
from aspose.words_foss.model.drawing.shape import Shape
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlcolor
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.shapetype import ShapeType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlcolor = _lazy_import(globals(), 'vmlcolor', 'aspose.words_foss.rw.vml', 'vmlcolor')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')


class VmlImagedataWriter:
    def __init__(self, shape: ShapeBase, builder: NrxXmlBuilder, context: IVmlShapeWriterContext) -> None:
        self.__builder = builder
        self.__shape = shape
        self.__context = context
        self.__image_bytes = None
        self.__image_name = None
        self.__image_title = None
        self.__image_source_full_name = None
        self.__image_crop_top = None
        self.__image_crop_bottom = None
        self.__image_crop_left = None
        self.__image_crop_right = None
        self.__image_transparent = None
        self.__image_contrast = None
        self.__image_brightness = None
        self.__image_gamma = None
        self.__image_dbl_cr_mod = None
        self.__image_gray_scale = None
        self.__image_bi_level = None
        self.__image_recolor = None

    def add_attribute(self, key: int, value: object) -> None:
        # Attributes not listed here (ImageActive, ImageFillCrMod, ImageLineCrMod,
        # ImageNoHitTest, ImagePreserveGrays, ImageRecolorExt, ImageRecolorExtCrMod)
        # and unknown keys change nothing.
        if key == shapeattr.ImageBiLevel:
            self.__image_bi_level = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.ImageBrightness:
            self.__image_brightness = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageBytes:
            self.__image_bytes = value
        elif key == shapeattr.ImageContrast:
            self.__image_contrast = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageCropBottom:
            self.__image_crop_bottom = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageCropLeft:
            self.__image_crop_left = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageCropRight:
            self.__image_crop_right = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageCropTop:
            self.__image_crop_top = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageDblCrMod:
            self.__image_dbl_cr_mod = self.__context.color_to_vml(value)
        elif key == shapeattr.ImageGamma:
            self.__image_gamma = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.ImageGrayScale:
            self.__image_gray_scale = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.ImageRecolor:
            color = DrColor(int(value))
            self.__image_recolor = vmlcolor.color_to_vml(DrColor(color.b, color.g, color.r))
        elif key == shapeattr.ImageSourceFullName:
            self.__image_source_full_name = value
        elif key == shapeattr.ImageTitle:
            self.__image_title = value
        elif key == shapeattr.ImageTransparent:
            self.__image_transparent = self.__context.color_to_vml(value)

    def check_add_title(self, title: str) -> bool:
        # When current node is inside complex element, it's necessary to write title for properly show image.
        # When title sets implicitly we have to write it.
        if not isinstance(self.__shape, Shape) or title is not None or self.__context.is_inside_field:
            return True

        s = self.__shape
        img_data = s.image_data

        # Skip title only for linked image.
        return img_data is None or s.shape_type != ShapeType.Image or not img_data.is_link_only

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
    def image_source_full_name(self) -> str:
        return self.__image_source_full_name

    @image_source_full_name.setter
    def image_source_full_name(self, value: str) -> None:
        self.__image_source_full_name = value

    def write(self) -> None:
        # WORDSNET-7968: ImageRecolor (recolortarget) also requires writing imagedata.
        if (self.__image_bytes is None and self.__image_source_full_name is None
                and self.__image_dbl_cr_mod is None and self.__image_recolor is None):
            return

        self.__builder.start_element("v:imagedata")

        # A linked image keeps its file reference in 'src'; an embedded one keeps
        # the internal reference in 'src' and the file reference in 'o:href'.
        self.__builder.write_attribute(self.__context.image_src_attribute_name, self.__image_name)

        if self.__image_bytes is not None and self.__image_source_full_name != self.__image_name:
            self.__builder.write_attribute(self.__context.image_href_attribute_name, self.__image_source_full_name)

        # The title is written even when empty, except for a linked image without a title.
        if self.check_add_title(self.__image_title):
            self.__builder.write_attribute_string("o:title", self.__image_title)

        self.__builder.write_attribute("croptop", self.__image_crop_top)
        self.__builder.write_attribute("cropbottom", self.__image_crop_bottom)
        self.__builder.write_attribute("cropleft", self.__image_crop_left)
        self.__builder.write_attribute("cropright", self.__image_crop_right)
        self.__builder.write_attribute("chromakey", self.__image_transparent)
        self.__builder.write_attribute("gain", self.__image_contrast)
        self.__builder.write_attribute("blacklevel", self.__image_brightness)
        self.__builder.write_attribute("gamma", self.__image_gamma)
        self.__builder.write_attribute("grayscale", self.__image_gray_scale)
        self.__builder.write_attribute("bilevel", self.__image_bi_level)
        self.__builder.write_attribute("embosscolor", self.__image_dbl_cr_mod)
        self.__builder.write_attribute("recolortarget", self.__image_recolor)

        self.__builder.end_element()