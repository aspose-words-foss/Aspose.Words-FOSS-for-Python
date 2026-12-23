from __future__ import annotations
from aspose.words_foss.rw.vml.vmlshapereaderbase import VmlShapeReaderBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlcolor
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.vml.vmlquantity import VmlQuantity
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlcolor = _lazy_import(globals(), 'vmlcolor', 'aspose.words_foss.rw.vml', 'vmlcolor')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    VmlQuantity = _lazy_import(globals(), 'VmlQuantity', 'aspose.words_foss.rw.vml.vmlquantity', 'VmlQuantity')
    WarningSource = _lazy_import(globals(), 'WarningSource', 'aspose.words_foss.model.document.warningsource', 'WarningSource')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class VmlExtrusionReader(VmlShapeReaderBase):

    @staticmethod
    def read_extrusion(shape: ShapeBase, reader: NrxXmlReader) -> None:
        while reader.move_to_next_attribute():
            value = reader.value
            name = reader.local_name

            if name == "ext":  # v:ext
                # Always "view", ignore.
                pass
            elif name == "specularity":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDSpecularAmount, value)
            elif name == "diffusity":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDDiffuseAmount, value)
            elif name == "shininess":
                shape.set_shape_attr_internal(shapeattr.TDShininess, reader.value_as_int)
            elif name == "edge":
                VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.TDEdgeThickness, value)
            elif name == "foredepth":
                VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.TDExtrudeForward, value)
            elif name == "backdepth":
                VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.TDExtrudeBackward, value)
            elif name == "plane":
                shape.set_shape_attr_internal(shapeattr.TDExtrudePlane, vmlenum.vml_to_plane_type(value))
            elif name == "color":
                shape.set_shape_attr_internal(shapeattr.TDExtrusionColor, vmlcolor.vml_to_color(value))
            elif name == "on":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TDOn, value)
            elif name == "metal":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TDMetallic, value)
            elif name == "lightface":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TDLightFace, value)
            elif name == "rotationangle":
                VmlExtrusionReader.set_rotation_angles(shape, value)
            elif name == "orientation":
                VmlExtrusionReader.set_3_d_int(shape, shapeattr.TDRotationAxisX, shapeattr.TDRotationAxisY, shapeattr.TDRotationAxisZ, value)
            elif name == "orientationangle":
                VmlShapeReaderBase.set_fixed_degrees_attribute(shape, shapeattr.TDRotationAngle, VmlQuantity(value))
            elif name == "rotationcenter":
                VmlExtrusionReader.set_rotation_center(shape, value)
            elif name == "render":
                shape.set_shape_attr_internal(shapeattr.TDRenderMode, vmlenum.vml_to_three_d_render_mode(value))
            elif name == "facet":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDTolerance, value)
            elif name == "viewpoint":
                VmlExtrusionReader.set_3_d_emus(shape, shapeattr.TDViewpointX, shapeattr.TDViewpointY, shapeattr.TDViewpointZ, value)
            elif name == "viewpointorigin":
                VmlShapeReaderBase.set_2_d_fixed(shape, shapeattr.TDOriginX, shapeattr.TDOriginY, value)
            elif name == "skewangle":
                VmlShapeReaderBase.set_fixed_degrees_attribute(shape, shapeattr.TDSkewAngle, VmlQuantity(value))
            elif name == "skewamt":
                VmlShapeReaderBase.set_percent_attribute(shape, shapeattr.TDSkewAmount, value)
            elif name == "brightness":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDAmbientIntensity, value)
            elif name == "lightposition":
                VmlExtrusionReader.set_3_d_int(shape, shapeattr.TDKeyX, shapeattr.TDKeyY, shapeattr.TDKeyZ, value)
            elif name == "lightlevel":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDKeyIntensity, value)
            elif name == "lightposition2":
                VmlExtrusionReader.set_3_d_int(shape, shapeattr.TDFillX, shapeattr.TDFillY, shapeattr.TDFillZ, value)
            elif name == "lightlevel2":
                VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDFillIntensity, value)
            elif name == "colormode":
                # Seems that MS Word does not use this attribute.
                pass
            elif name == "lockrotationcenter":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TDConstrainRotation, value)
            elif name == "autorotationcenter":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TDRotationCenterAuto, value)
            elif name == "type":
                if value == "perspective":
                    shape.set_shape_attr_internal(shapeattr.TDParallel, False)
            elif name == "lightharsh":
                VmlShapeReaderBase.set_bool_attribute(shape, shapeattr.TDKeyHarsh, value)
            elif name == "lightharsh2":
                # WORDSNET-19213 Added handling of invalid values.
                VmlShapeReaderBase.set_bool_attribute_force(shape, shapeattr.TDFillHarsh, value)
            else:
                reader.warn(WarningType.MinorFormattingLoss, WarningSource.Shapes, VmlShapeReaderBase.WarningMessageFormat.format(reader.local_name))

    @staticmethod
    def set_3_d_emus(shape: ShapeBase, attrX: int, attrY: int, attrZ: int, value: str) -> None:
        attr_values = VmlShapeReaderBase.vml_to_quantity_array(value)

        VmlShapeReaderBase.set_emus_attribute(shape, attrX, attr_values[0])

        if len(attr_values) > 1:
            VmlShapeReaderBase.set_emus_attribute(shape, attrY, attr_values[1])

        if len(attr_values) > 2:
            VmlShapeReaderBase.set_emus_attribute(shape, attrZ, attr_values[2])

    @staticmethod
    def set_3_d_int(shape: ShapeBase, attrX: int, attrY: int, attrZ: int, value: str) -> None:
        attr_values = value.split(',')

        VmlShapeReaderBase.set_int_attribute(shape, attrX, attr_values[0])

        if len(attr_values) > 1:
            VmlShapeReaderBase.set_int_attribute(shape, attrY, attr_values[1])

        if len(attr_values) > 2:
            VmlShapeReaderBase.set_int_attribute(shape, attrZ, attr_values[2])

    @staticmethod
    def set_rotation_angles(shape: ShapeBase, value: str) -> None:
        attr_values = VmlShapeReaderBase.vml_to_quantity_array(value)

        VmlShapeReaderBase.set_fixed_degrees_attribute(shape, shapeattr.TDRotationAngleX, attr_values[0])

        if len(attr_values) > 1:
            VmlShapeReaderBase.set_fixed_degrees_attribute(shape, shapeattr.TDRotationAngleY, attr_values[1])

    @staticmethod
    def set_rotation_center(shape: ShapeBase, value: str) -> None:
        attr_values = VmlShapeReaderBase.vml_to_quantity_array(value)

        VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDRotationCenterX, attr_values[0])

        if len(attr_values) > 1:
            VmlShapeReaderBase.set_fixed_attribute(shape, shapeattr.TDRotationCenterY, attr_values[1])

        if len(attr_values) > 2:
            VmlShapeReaderBase.set_emus_attribute(shape, shapeattr.TDRotationCenterZ, attr_values[2])