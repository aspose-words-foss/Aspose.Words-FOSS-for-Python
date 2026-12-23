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
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.io import streamutil
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.drawing.ole.forms2olecontrol import Forms2OleControl
    from aspose.words_foss.model.drawing.ole.core.htmlolecontrol import HtmlOleControl
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.shapetype import ShapeType
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    ShapeType = _lazy_import(globals(), 'ShapeType', 'aspose.words_foss.model.drawing.shapetype', 'ShapeType')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


class DocumentBuilder_partial_part_7:
    def insert_forms_2_ole_control(self, forms2OleControl: Forms2OleControl) -> Shape:
        shape = Shape(self._DocumentBuilder__doc, ShapeMarkupLanguage.Vml)
        shape.set_shape_type(ShapeType.OleControl)

        shape.run_pr = self.get_run_pr_copy()
        shape.relative_horizontal_position = RelativeHorizontalPosition.Default
        shape.left = 0
        shape.relative_vertical_position = RelativeVerticalPosition.TextFrameDefault
        shape.top = 0
        shape.wrap_type = WrapType.Inline

        # Note, it is important that the Width and Height would be greater than 0. Otherwise,
        # for example, DOC writer will not write this shape at all (see Picf.IsValid())
        shape.set_width_safe(forms2OleControl.width)
        shape.set_height_safe(forms2OleControl.height)

        shape.set_shape_attr_internal(shapeattr.OleObject, forms2OleControl)

        self.insert_node(shape)

        return shape

    def insert_horizontal_rule(self) -> Shape:
        shape = Shape.create_horizontal_rule(self._DocumentBuilder__doc)
        self.insert_node(shape)
        return shape

    def insert_html_ole_control(self, htmlOleControl: HtmlOleControl, presentation: typing.IO[bytes]) -> Shape:

        shape = self.insert_ole_image(presentation)
        shape.set_shape_type(ShapeType.OleControl)
        shape.set_shape_attr_internal(shapeattr.OleObject, htmlOleControl)

        return shape

    @overload
    def insert_ole_image(self, imageStream: typing.IO[bytes], /) -> Shape: ...
    @overload
    def insert_ole_image(self, imageBytes: list[int], /) -> Shape: ...
    def insert_ole_image(self, imageStream: typing.IO[bytes] | list[int], /) -> Shape:
        if isinstance(imageStream, list):
            image_bytes = imageStream
        else:
            image_bytes = streamutil.copy_stream_to_byte_array(imageStream)
        if image_bytes is None:
            raise ArgumentNullException("imageBytes")

        shape = Shape(self._DocumentBuilder__doc, ShapeMarkupLanguage.Vml)
        shape.set_shape_type(ShapeType.Image)

        shape.run_pr = self.get_run_pr_copy()
        shape.image_data.image_bytes = image_bytes
        shape.relative_horizontal_position = RelativeHorizontalPosition.Default
        shape.left = 0
        shape.relative_vertical_position = RelativeVerticalPosition.TextFrameDefault
        shape.top = 0
        shape.wrap_type = WrapType.Inline

        # We presume we are inserting a top level shape, it has to be inserted into the tree
        # for the shape size validation below to work properly.
        self.insert_node(shape)

        # Set shape size either to the image size or to the specified size.
        # If auto-setting to the image size, limit the size to max allowed shape size to avoid throwing.
        image_size = shape.image_data.image_size
        shape.set_size_safe(image_size.width_points, image_size.height_points)

        return shape


from inspect import getattr_static as _static

DocumentBuilder_partial_part_7.insert_forms_2_ole_control = _api.keywords(_static(DocumentBuilder_partial_part_7, 'insert_forms_2_ole_control'), False, [['forms2OleControl']])
