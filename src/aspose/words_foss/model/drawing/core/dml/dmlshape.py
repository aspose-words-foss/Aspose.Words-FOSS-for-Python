from __future__ import annotations
from aspose.words_foss.model.drawing.core.dml.dmlshapebase import DmlShapeBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.model.drawing.core.dml.dmlnode import DmlNode
    from aspose.words_foss.model.drawing.core.dml.dmlnodetype import DmlNodeType
    from aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode import DmlShapeAutoFitMode
    from aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties import DmlTextBodyProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextshape import DmlTextShape
    from aspose.words_foss.model.nodes.inodecloninglistener import INodeCloningListener
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    DmlNodeType = _lazy_import(globals(), 'DmlNodeType', 'aspose.words_foss.model.drawing.core.dml.dmlnodetype', 'DmlNodeType')
    DmlShapeAutoFitMode = _lazy_import(globals(), 'DmlShapeAutoFitMode', 'aspose.words_foss.model.drawing.core.dml.text.dmlshapeautofitmode', 'DmlShapeAutoFitMode')
    DmlTextBodyProperties = _lazy_import(globals(), 'DmlTextBodyProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmltextbodyproperties', 'DmlTextBodyProperties')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')


class DmlShape(DmlShapeBase):
    def __init__(self, shapeType: DmlNodeType) -> None:
        super().__init__()
        self.__text_shape: DmlTextShape = None
        if (shapeType != DmlNodeType.Shape and
                shapeType != DmlNodeType.WordprocessingShape and
                shapeType != DmlNodeType.ConnectorShape):
            raise ArgumentException("DmlShape cannot be created with the specified DmlNodeType")
        self.__shape_type: DmlNodeType = shapeType

    @property
    def auto_height(self) -> bool:
        # todo alexnosk: Consider adding Type property to AutoFitMode to avoid using 'is' operator where possible.
        return isinstance(self.text_body_pr.auto_fit_mode, DmlShapeAutoFitMode)

    @property
    def auto_width(self) -> bool:
        return self.text_body_pr.text_wrapping_type == TextBoxWrapMode.None_

    def clone(self, isCloneChildren: bool, cloningListener: INodeCloningListener) -> DmlNode:
        lhs = super().clone(isCloneChildren, cloningListener)

        if self.__text_shape is not None:
            lhs.__text_shape = self.__text_shape.clone()

        return lhs

    @property
    def dml_node_type(self) -> DmlNodeType:
        return self.__shape_type

    @property
    def is_update_dimensions_from_relative(self) -> bool:
        # Always update dimensions from relative if shape does not have textbox.
        if not self.dml.has_textbox:
            return True

        angle = self.transform.rotation.value_in_degrees
        angle = mathutil.normalize_angle(angle)

        # WORDSNET-12642 MS Word seems do not use updated size when textbox shape is 45, 90 or 270 degrees rotated.
        # Have no idea why these angles only, but do the same.
        is_exception_angle = (mathutil.are_equal(angle, 45.0) or
                              mathutil.are_equal(angle, 90.0) or
                              mathutil.are_equal(angle, 270.0))

        # When text is upright (i.e. it is not rotated with shape) size is always updated from percent.
        return (not is_exception_angle) or self.text_body_pr.is_text_upright

    def should_build_using_squeezed_size(self) -> bool:
        # Return true for all geometries except custom drawings (no preset geometry),
        # and also for textboxes, even if they have custom geometry.
        return stringutil.has_chars(self.geometry.preset_name) or self.dml.has_textbox

    @property
    def text_body_pr(self) -> DmlTextBodyProperties:
        return (self.text_shape.text_body.properties
                if self.text_shape is not None
                else DmlTextBodyProperties())

    @property
    def text_shape(self) -> DmlTextShape:
        return self.__text_shape

    @text_shape.setter
    def text_shape(self, value: DmlTextShape) -> None:
        self.__text_shape = value