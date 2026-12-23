from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.rw.vml import vmlenum
    from aspose.words_foss.rw.vml import vmlutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.vml.ivmlshapewritercontext import IVmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.drawing.core.planetype import PlaneType
    from aspose.words_foss.model.drawing.core.threedrendermode import ThreeDRenderMode
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    vmlenum = _lazy_import(globals(), 'vmlenum', 'aspose.words_foss.rw.vml', 'vmlenum')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    PlaneType = _lazy_import(globals(), 'PlaneType', 'aspose.words_foss.model.drawing.core.planetype', 'PlaneType')
    ThreeDRenderMode = _lazy_import(globals(), 'ThreeDRenderMode', 'aspose.words_foss.model.drawing.core.threedrendermode', 'ThreeDRenderMode')


class VmlExtrusionWriter:
    def __init__(self, builder: NrxXmlBuilder, context: IVmlShapeWriterContext) -> None:
        self.__builder: NrxXmlBuilder = builder
        self.__context: IVmlShapeWriterContext = context
        self.__attr_count: int = 0
        self.__td_specular_amount: str = None
        self.__td_diffuse_amount: str = None
        self.__td_shininess: str = None
        self.__td_edge_thickness: str = None
        self.__td_extrude_forward: str = None
        self.__td_extrude_backward: str = None
        self.__td_extrude_plane: str = None
        self.__td_extrusion_color: str = None
        self.__td_on: str = None
        self.__td_metallic: str = None
        self.__td_light_face: str = None
        self.__td_rotation_angle_y: str = None
        self.__td_rotation_angle_x: str = None
        self.__td_rotation_axis_x: str = None
        self.__td_rotation_axis_y: str = None
        self.__td_rotation_axis_z: str = None
        self.__td_rotation_angle: str = None
        self.__td_rotation_center_x: str = None
        self.__td_rotation_center_y: str = None
        self.__td_rotation_center_z: str = None
        self.__td_render_mode: str = None
        self.__td_tolerance: str = None
        self.__td_viewpoint_x: str = None
        self.__td_viewpoint_y: str = None
        self.__td_viewpoint_z: str = None
        self.__td_origin_x: str = None
        self.__td_origin_y: str = None
        self.__td_skew_angle: str = None
        self.__td_skew_amount: str = None
        self.__td_ambient_intensity: str = None
        self.__td_key_x: str = None
        self.__td_key_y: str = None
        self.__td_key_z: str = None
        self.__td_key_intensity: str = None
        self.__td_fill_x: str = None
        self.__td_fill_y: str = None
        self.__td_fill_z: str = None
        self.__td_fill_intensity: str = None
        self.__td_constrain_rotation: str = None
        self.__td_rotation_center_auto: str = None
        self.__td_parallel: str = None
        self.__td_key_harsh: str = None
        self.__td_fill_harsh: str = None

    def add_attribute(self, key: int, value: object) -> None:
        # Determine if the added attribute is written inside 'v:extrusion' element.
        # This is done to avoid writing of the empty 'v:extrusion' declaration.
        if isinstance(value, bool):
            if key in (
                shapeattr.TDParallel,
                shapeattr.TDLightFace,
                shapeattr.TDConstrainRotation,
                shapeattr.TDKeyHarsh,
            ):
                # these values are true by default
                if not bool(value):
                    self.__attr_count += 1
            else:
                # other possible values are false by default
                if bool(value):
                    self.__attr_count += 1
        else:
            self.__attr_count += 1

        if key == shapeattr.TDAmbientIntensity:
            self.__td_ambient_intensity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDConstrainRotation:
            self.__td_constrain_rotation = vmlutil.bool_to_vml(value, True)
        elif key == shapeattr.TDDiffuseAmount:
            self.__td_diffuse_amount = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDEdgeThickness:
            self.__td_edge_thickness = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.TDExtrudeBackward:
            self.__td_extrude_backward = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.TDExtrudeForward:
            self.__td_extrude_forward = vmlutil.emu_to_vml_points(int(value))
        elif key == shapeattr.TDExtrudePlane:
            self.__td_extrude_plane = vmlenum.plane_type_to_vml(PlaneType(value))
        elif key == shapeattr.TDExtrusionColor:
            self.__td_extrusion_color = self.__context.color_to_vml(value)
        elif key in (
            shapeattr.TDExtrusionColorExt,
            shapeattr.TDExtrusionColorExtCMY,
            shapeattr.TDExtrusionColorExtK,
            shapeattr.TDExtrusionColorExtMod,
        ):
            # RK Why nothing?
            pass
        elif key == shapeattr.TDFillHarsh:
            self.__td_fill_harsh = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.TDFillIntensity:
            self.__td_fill_intensity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDFillX:
            self.__td_fill_x = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDFillY:
            self.__td_fill_y = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDFillZ:
            self.__td_fill_z = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDKeyHarsh:
            self.__td_key_harsh = vmlutil.bool_to_vml(value, True)
        elif key == shapeattr.TDKeyIntensity:
            self.__td_key_intensity = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDKeyX:
            self.__td_key_x = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDKeyY:
            self.__td_key_y = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDKeyZ:
            self.__td_key_z = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDLightFace:
            self.__td_light_face = vmlutil.bool_to_vml(value, True)
        elif key == shapeattr.TDMetallic:
            self.__td_metallic = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.TDOn:
            self.__td_on = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.TDOriginX:
            self.__td_origin_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDOriginY:
            self.__td_origin_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDParallel:
            if not bool(value):
                self.__td_parallel = "perspective"
        elif key == shapeattr.TDRenderMode:
            self.__td_render_mode = vmlenum.three_d_render_mode_to_vml(ThreeDRenderMode(value))
        elif key == shapeattr.TDRotationAngle:
            self.__td_rotation_angle = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDRotationAngleX:
            self.__td_rotation_angle_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDRotationAngleY:
            self.__td_rotation_angle_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDRotationAxisX:
            self.__td_rotation_axis_x = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDRotationAxisY:
            self.__td_rotation_axis_y = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDRotationAxisZ:
            self.__td_rotation_axis_z = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDRotationCenterAuto:
            self.__td_rotation_center_auto = vmlutil.bool_to_vml(value, False)
        elif key == shapeattr.TDRotationCenterX:
            self.__td_rotation_center_x = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDRotationCenterY:
            self.__td_rotation_center_y = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDRotationCenterZ:
            self.__td_rotation_center_z = vmlutil.emu_to_vml_millimeters(int(value))
        elif key == shapeattr.TDShininess:
            self.__td_shininess = formatterpal.int_to_xml(int(value))
        elif key == shapeattr.TDSkewAmount:
            self.__td_skew_amount = vmlutil.percents_to_vml(int(value))
        elif key == shapeattr.TDSkewAngle:
            self.__td_skew_angle = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDSpecularAmount:
            self.__td_specular_amount = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDTolerance:
            self.__td_tolerance = vmlutil.fixed_to_vml(value)
        elif key == shapeattr.TDUseExtrusionColor:
            # Ignored.
            pass
        elif key == shapeattr.TDViewpointX:
            self.__td_viewpoint_x = vmlutil.emu_to_vml_millimeters(int(value))
        elif key == shapeattr.TDViewpointY:
            self.__td_viewpoint_y = vmlutil.emu_to_vml_millimeters(int(value))
        elif key == shapeattr.TDViewpointZ:
            self.__td_viewpoint_z = vmlutil.emu_to_vml_millimeters(int(value))

    def write(self) -> None:
        if self.__attr_count <= 0:
            return

        self.__builder.start_element("o:extrusion")

        self.__builder.write_attribute("v:ext", "view")
        self.__builder.write_attribute("specularity", self.__td_specular_amount)
        self.__builder.write_attribute("diffusity", self.__td_diffuse_amount)
        self.__builder.write_attribute("shininess", self.__td_shininess)
        self.__builder.write_attribute("edge", self.__td_edge_thickness)
        self.__builder.write_attribute("foredepth", self.__td_extrude_forward)
        self.__builder.write_attribute("backdepth", self.__td_extrude_backward)
        self.__builder.write_attribute("plane", self.__td_extrude_plane)
        self.__builder.write_attribute("color", self.__td_extrusion_color)
        self.__builder.write_attribute("on", self.__td_on)
        self.__builder.write_attribute("metal", self.__td_metallic)
        self.__builder.write_attribute("lightface", self.__td_light_face)
        self.__builder.write_set("rotationangle", self.__td_rotation_angle_x, self.__td_rotation_angle_y)
        self.__builder.write_set("orientation", self.__td_rotation_axis_x, self.__td_rotation_axis_y, self.__td_rotation_axis_z)
        self.__builder.write_attribute("orientationangle", self.__td_rotation_angle)
        self.__builder.write_set("rotationcenter", self.__td_rotation_center_x, self.__td_rotation_center_y, self.__td_rotation_center_z)
        self.__builder.write_attribute("render", self.__td_render_mode)
        self.__builder.write_attribute("facet", self.__td_tolerance)
        self.__builder.write_set("viewpoint", self.__td_viewpoint_x, self.__td_viewpoint_y, self.__td_viewpoint_z)
        self.__builder.write_set("viewpointorigin", self.__td_origin_x, self.__td_origin_y)
        self.__builder.write_attribute("skewangle", self.__td_skew_angle)
        self.__builder.write_attribute("skewamt", self.__td_skew_amount)
        self.__builder.write_attribute("brightness", self.__td_ambient_intensity)
        self.__builder.write_set("lightposition", self.__td_key_x, self.__td_key_y, self.__td_key_z)
        self.__builder.write_attribute("lightlevel", self.__td_key_intensity)
        self.__builder.write_set("lightposition2", self.__td_fill_x, self.__td_fill_y, self.__td_fill_z)
        self.__builder.write_attribute("lightlevel2", self.__td_fill_intensity)
        # colormode - ignored in WordML
        self.__builder.write_attribute("lockrotationcenter", self.__td_constrain_rotation)
        self.__builder.write_attribute("autorotationcenter", self.__td_rotation_center_auto)
        self.__builder.write_attribute("type", self.__td_parallel)
        self.__builder.write_attribute("lightharsh", self.__td_key_harsh)
        self.__builder.write_attribute("lightharsh2", self.__td_fill_harsh)

        self.__builder.end_element()  # o:extrusion