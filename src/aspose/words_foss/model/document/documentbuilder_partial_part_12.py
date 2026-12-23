from __future__ import annotations

import typing
from typing import overload


from aspose.words_foss.model.drawing.relativehorizontalposition import RelativeHorizontalPosition
from aspose.words_foss.model.drawing.relativeverticalposition import RelativeVerticalPosition
from aspose.words_foss.model.drawing.shape import Shape
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import NotSupportedException
    from aspose.foundation.base import argumentutil
    from aspose.foundation.common import systempal
    from aspose.foundation.images import imageutil
    from aspose.foundation.io import streamutil
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture import DmlCnvPrPicture
    from aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader import DmlGeometryReader
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties import DmlNvDrawingProperties
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture import DmlNvPrPicture
    from aspose.words_foss.model.drawing.core.dml.dmlpicture import DmlPicture
    from aspose.words_foss.model.settings.mswordversioncore import MsWordVersionCore
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction
    from aspose.words_foss.model.loading.resourceloadingargs import ResourceLoadingArgs
    from aspose.words_foss.model.loading.resourcetype import ResourceType
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.sized import SizeD
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    imageutil = _lazy_import(globals(), 'imageutil', 'aspose.foundation.images', 'imageutil')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    DmlBlipFill = _lazy_import(globals(), 'DmlBlipFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill', 'DmlBlipFill')
    DmlCnvPrPicture = _lazy_import(globals(), 'DmlCnvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlcnvprpicture', 'DmlCnvPrPicture')
    DmlGeometryReader = _lazy_import(globals(), 'DmlGeometryReader', 'aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader', 'DmlGeometryReader')
    DmlNvDrawingProperties = _lazy_import(globals(), 'DmlNvDrawingProperties', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvdrawingproperties', 'DmlNvDrawingProperties')
    DmlNvPrPicture = _lazy_import(globals(), 'DmlNvPrPicture', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmlnvprpicture', 'DmlNvPrPicture')
    DmlPicture = _lazy_import(globals(), 'DmlPicture', 'aspose.words_foss.model.drawing.core.dml.dmlpicture', 'DmlPicture')
    MsWordVersionCore = _lazy_import(globals(), 'MsWordVersionCore', 'aspose.words_foss.model.settings.mswordversioncore', 'MsWordVersionCore')
    ResourceLoadingAction = _lazy_import(globals(), 'ResourceLoadingAction', 'aspose.words_foss.model.loading.resourceloadingaction', 'ResourceLoadingAction')
    ResourceLoadingArgs = _lazy_import(globals(), 'ResourceLoadingArgs', 'aspose.words_foss.model.loading.resourceloadingargs', 'ResourceLoadingArgs')
    ResourceType = _lazy_import(globals(), 'ResourceType', 'aspose.words_foss.model.loading.resourcetype', 'ResourceType')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class DocumentBuilder_partial_part_12:
    @overload
    def insert_image(self, image: SKBitmap, /) -> Shape: ...
    @overload
    def insert_image(self, fileName: str, /) -> Shape: ...
    @overload
    def insert_image(self, stream: typing.IO[bytes], /) -> Shape: ...
    @overload
    def insert_image(self, imageBytes: list[int], /) -> Shape: ...
    @overload
    def insert_image(self, image: SKBitmap, width: float, height: float, /) -> Shape: ...
    @overload
    def insert_image(self, fileName: str, width: float, height: float, /) -> Shape: ...
    @overload
    def insert_image(self, stream: typing.IO[bytes], width: float, height: float, /) -> Shape: ...
    @overload
    def insert_image(self, imageBytes: list[int], width: float, height: float, /) -> Shape: ...
    @overload
    def insert_image(self, image: SKBitmap, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    @overload
    def insert_image(self, fileName: str, horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    @overload
    def insert_image(self, stream: typing.IO[bytes], horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    @overload
    def insert_image(self, imageBytes: list[int], horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, /) -> Shape: ...
    @overload
    def insert_image(self, imageBytes: list[int], horzPos: RelativeHorizontalPosition, left: float, vertPos: RelativeVerticalPosition, top: float, width: float, height: float, wrapType: WrapType, considerExifOrientation: bool, /) -> Shape: ...
    def insert_image(self, image: SKBitmap | str | typing.IO[bytes] | list[int], width: float | RelativeHorizontalPosition = ..., height: float = ..., vertPos: RelativeVerticalPosition = ..., top: float = ..., width_6: float = ..., height_7: float = ..., wrapType: WrapType = ..., considerExifOrientation: bool = ..., /) -> Shape:
        if isinstance(image, (bytes, bytearray, memoryview)):
            image = list(image)
        if vertPos is ...:
            # InsertImage(image), InsertImage(image, width, height): the 8-argument form
            # with the defaults; a missing size is -1.
            if width is ...:
                width = -1.0
                height = -1.0
            horz_pos = RelativeHorizontalPosition.Default
            left = 0.0
            vert_pos = RelativeVerticalPosition.TextFrameDefault
            top = 0.0
            shape_width = width
            shape_height = height
            wrap_type = WrapType.Inline
            consider_exif = True
        else:
            horz_pos = width
            left = height
            vert_pos = vertPos
            shape_width = width_6
            shape_height = height_7
            wrap_type = wrapType
            consider_exif = True if considerExifOrientation is ... else considerExifOrientation

        if isinstance(image, str):
            # InsertImage(fileName, ...)
            argumentutil.check_has_chars(image, "fileName")

            # andrnosk: WORDSNET-927 Allow user to handle loading external resources.
            callback = self.document.resource_loading_callback
            if callback is not None:
                args = ResourceLoadingArgs("", image, ResourceType.Image)
                action = callback.resource_loading(args)
                if action == ResourceLoadingAction.Default:
                    pass
                elif action == ResourceLoadingAction.Skip:
                    return None
                elif action == ResourceLoadingAction.UserProvided:
                    return self.insert_image(args.get_data(), horz_pos, left, vert_pos, top, shape_width, shape_height, wrap_type)
                else:
                    return None

            with systempal.open_stream_from_href(image) as stream:
                return self.insert_image(stream, horz_pos, left, vert_pos, top, shape_width, shape_height, wrap_type)

        if isinstance(image, list):
            # InsertImage(imageBytes, ...) and its form with considerExifOrientation
            image_bytes = image
            is_gif = False
            if imageutil.is_gif(image_bytes):
                # Passed GIF image must be valid. So, check that the bitmap may be created.
                with BitmapPal(image_bytes):
                    is_gif = True

            image_size = None  # Size calculated based on the image data.

            doc = self._DocumentBuilder__doc
            is_word_2007_or_higher = (
                doc.compatibility_options.msw_version > MsWordVersionCore.Word2007
                or doc.compatibility_options.msw_version == MsWordVersionCore.Unspecified
            )

            # If MS Word version is higher then Word2007 or not specified
            # insert image as DML shape, in other cases as VML shape.
            if is_word_2007_or_higher:
                shape = Shape(doc, ShapeMarkupLanguage.Dml)

                picture = DmlPicture()
                picture.geometry = DmlGeometryReader.get_preset_geometry("rect")
                picture.blip_fill = DmlBlipFill()
                picture.blip_fill.blip.document = doc

                # Dml shape requires NvDrawingProperties.Id.
                nv_pr_picture = DmlNvPrPicture()

                # WORDSNET-18867 Use unique value for "cNvPr" identifier which differ from identifier of the shape.
                nv_pr_picture.nv_drawing_properties = DmlNvDrawingProperties(doc.get_next_shape_id(), "")
                nv_pr_picture.c_nv_properties = DmlCnvPrPicture()
                picture.non_visual_pr = nv_pr_picture
                shape.set_shape_type(ShapeType.Image)
                shape.dml_node = picture
            else:
                shape = Shape(doc, ShapeType.Image)

            # Check whether the image is SVG. In this case it can be stored in DOCX document as svgBlip extension.
            if imageutil.is_svg(image_bytes):
                raise NotSupportedException("FOSS")

            # WORDSNET-1786 Allow inserting GIF images into the document.
            if is_word_2007_or_higher and is_gif:
                shape.dml_node.blip_fill.blip.embed_image = image_bytes

                # Set image size to avoid bytes conversion while updating shape size.
                gif_size = imageutil.get_gif_size(image_bytes)
                image_size = SizeD(gif_size.width_points, gif_size.height_points)
            else:
                shape.image_data.image_bytes = image_bytes

            shape.run_pr = self.get_run_pr_copy()
            shape.relative_horizontal_position = horz_pos
            shape.left = left
            shape.relative_vertical_position = vert_pos
            shape.top = top
            shape.wrap_type = wrap_type

            # WORDSNET-15504 Mimic MSW behavior, and set AspectRatioLocked true for ShapeType.Image.
            shape.aspect_ratio_locked = True

            # We presume we are inserting a top level shape, it has to be inserted into the tree
            # for the shape size validation below to work properly.
            self.insert_node(shape)

            # WORDSNET-22466 Update shape orientation according to EXIF data for DML shape.
            rotation_ang = 0.0
            if consider_exif and is_word_2007_or_higher and imageutil.is_jpeg(image_bytes):
                rotation_ang = self.update_image_orientation(shape, image_bytes)

            # Set shape size either to the image size or to the specified size.
            shape.set_size_safe(shape_width, shape_height, image_size, rotation_ang)

            # Set angle after the size. Because effect extends are added with the rotation.
            if rotation_ang > 0:
                shape.rotation = rotation_ang

            return shape

        if hasattr(image, "read"):
            # InsertImage(stream, ...)
            image_bytes = streamutil.copy_stream_to_byte_array(image)
            return self.insert_image(image_bytes, horz_pos, left, vert_pos, top, shape_width, shape_height, wrap_type)

        # InsertImage(image, ...) with a SKBitmap
        if image is None:
            raise ArgumentNullException("image")
        with MemoryStream() as stream:
            BitmapPal.save_native_image_for_word_97(image, stream)
            return self.insert_image(stream, horz_pos, left, vert_pos, top, shape_width, shape_height, wrap_type)


from inspect import getattr_static as _static

DocumentBuilder_partial_part_12.insert_image = _api.keywords(_static(DocumentBuilder_partial_part_12, 'insert_image'), False, [['image'], ['fileName'], ['stream'], ['imageBytes'], ['image', 'width', 'height'], ['fileName', 'width', 'height'], ['stream', 'width', 'height'], ['imageBytes', 'width', 'height'], ['image', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType'], ['fileName', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType'], ['stream', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType'], ['imageBytes', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType'], ['imageBytes', 'horzPos', 'left', 'vertPos', 'top', 'width', 'height', 'wrapType', 'considerExifOrientation']])
