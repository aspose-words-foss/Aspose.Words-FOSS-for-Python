from __future__ import annotations
from aspose.words_foss.rw.vml.vmlshapereaderbase import VmlShapeReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlcolor
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.words_foss.model.document import warningsource
    from aspose.words_foss.model.document import warningtype
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlcolor = _lazy_import(globals(), 'vmlcolor', 'aspose.words_foss.rw.vml', 'vmlcolor')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    warningsource = _lazy_import(globals(), 'warningsource', 'aspose.words_foss.model.document', 'warningsource')
    warningtype = _lazy_import(globals(), 'warningtype', 'aspose.words_foss.model.document', 'warningtype')


class VmlShadowReader(VmlShapeReaderBase):

    @staticmethod
    def read_shadow(shape: ShapeBase, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            value = reader.value
            local_name = reader.local_name
            if local_name == "on":
                # WORDSNET-12666: if the value cannot be read, the default (true) is set.
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.ShadowOn, value, True)
            elif local_name == "type":
                shape.set_shape_attr_internal(shapeattr.ShadowType, vmlenum.vml_to_shadow_type(value))
            elif local_name == "color":
                shape.set_shape_attr_internal(shapeattr.ShadowColor, vmlcolor.vml_to_color(value))
            elif local_name == "color2":
                shape.set_shape_attr_internal(shapeattr.ShadowHighlight, vmlcolor.vml_to_color(value))
            elif local_name == "opacity":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.ShadowOpacity, value)
            elif local_name == "origin":
                VmlShapeReaderBase.set_2_d_fixed(shape, shapeattr.ShadowOriginX, shapeattr.ShadowOriginY, value)
            elif local_name == "offset":
                VmlShadowReader.set_2_d_emus(shape, shapeattr.ShadowOffsetX, shapeattr.ShadowOffsetY, value)
            elif local_name == "offset2":
                VmlShadowReader.set_2_d_emus(shape, shapeattr.ShadowSecondOffsetX, shapeattr.ShadowSecondOffsetY, value)
            elif local_name == "matrix":
                VmlShadowReader.set_shadow_matrix(shape, value)
            elif local_name == "obscured":
                # WORDSNET-19502: invalid values are handled.
                VmlShapeReaderBase.set_bool_attribute_force(shape, shapeattr.ShadowObscured, value)
            else:
                reader.warn(
                    warningtype.WarningType.MinorFormattingLoss,
                    warningsource.WarningSource.Shapes,
                    VmlShapeReaderBase.WarningMessageFormat.format(local_name),
                )

    @staticmethod
    def set_2_d_emus(shape: ShapeBase, attrX: int, attrY: int, value: str) -> None:
        attr_values = VmlShapeReaderBase.vml_to_quantity_array(value)

        VmlShapeReaderBase.set_emus_attribute(shape, attrX, attr_values[0])

        if len(attr_values) > 1:
            VmlShapeReaderBase.set_emus_attribute(shape, attrY, attr_values[1])

    @staticmethod
    def set_shadow_matrix(shape: ShapeBase, matrix: str) -> None:
        values = matrix.split(',')

        index = 0
        max_index = len(values) - 1

        for attr in range(shapeattr.ShadowScaleXtoX, shapeattr.ShadowScaleYtoY + 1):
            VmlShapeReaderBase.set_fixed_attribute(shape, attr, values[index])

            index += 1

            if index > max_index:
                return

        for attr in range(shapeattr.ShadowPerspectiveX, shapeattr.ShadowPerspectiveY + 1):
            value = values[index]

            if value != "":
                shape.set_shape_attr_internal(attr, vmlutil.vml_to_perspective(value))

            index += 1

            if index > max_index:
                return