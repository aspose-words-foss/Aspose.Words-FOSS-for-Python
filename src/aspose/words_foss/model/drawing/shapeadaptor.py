from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import convertutilcore
    from aspose.words_foss.model.drawing.core.dml.dmlshape import DmlShape
    from aspose.words_foss.model.drawing.shapemarkuplanguage import ShapeMarkupLanguage
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    DmlShape = _lazy_import(globals(), 'DmlShape', 'aspose.words_foss.model.drawing.core.dml.dmlshape', 'DmlShape')
    ShapeMarkupLanguage = _lazy_import(globals(), 'ShapeMarkupLanguage', 'aspose.words_foss.model.drawing.shapemarkuplanguage', 'ShapeMarkupLanguage')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.shape import Shape


class ShapeAdaptor:
    def __init__(self, shape: 'Shape') -> None:
        if shape.markup_language == ShapeMarkupLanguage.Dml:
            dml_shape = shape.dml_node
            if not isinstance(dml_shape, DmlShape):
                dml_shape = None
            if dml_shape is None or dml_shape.text_shape is None:
                self.__wrap_mode = TextBoxWrapMode.None_
                self.__margins = 0.0
            else:
                # Get from text body properties.
                body_pr = dml_shape.text_shape.text_body.properties
                self.__wrap_mode = body_pr.text_wrapping_type
                margins_emu = body_pr.left_inset + body_pr.right_inset
                self.__margins = convertutilcore.emu_to_point(margins_emu)
        else:
            # TextBox should work for a VML shape.
            text_box = shape.text_box
            self.__wrap_mode = text_box.text_box_wrap_mode
            self.__margins = text_box.internal_margin_left + text_box.internal_margin_right

        # I had an idea to use shape content rectangle computed in the layout here.
        # There is experimental code to access it from here via PageLayout and ShapeInfo @dmitry.matveenko/tbl_27620_textBox.
        # But eventually I decided against it as it is simpler just to compute the grid in the layout as well.
        self.__content_width = self.get_content_width_from_properties(shape)
        # A condition not to re-calculate fixed layout grids inside text boxes was introduced
        # to preserve grids computed during layout stage.

    @property
    def content_width(self) -> float:
        return self.__content_width

    def get_content_width_from_properties(self, shape: 'Shape') -> float:
        content_width = shape.width - self.__margins
        stroke = shape.stroke
        if stroke.on:
            content_width -= stroke.weight  # half-sum of the two border sides

        return content_width

    @property
    def margins(self) -> float:
        return self.__margins

    @property
    def wrap_mode(self) -> TextBoxWrapMode:
        return self.__wrap_mode