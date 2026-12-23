from __future__ import annotations
from typing import overload

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.dml.writer import dmlbasicswriter
    from aspose.words_foss.rw.dml.writer import dmlcolorwriter
    from aspose.words_foss.model.drawing.core.dml import dmlenum
    from aspose.words_foss.rw.dml.writer import dmlextensionlistwriter
    from aspose.words_foss.rw.dml.writer import dmlnamespaceutil
    from aspose.words_foss.model.drawing.core.dml import dmlpercentageutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbackdropplane import DmlBackdropPlane
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevel import DmlBevel
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlcamera import DmlCamera
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmllightrig import DmlLightRig
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlrotation3d import DmlRotation3D
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlscene3dproperties import DmlScene3DProperties
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlshape3dproperties import DmlShape3DProperties
    from aspose.words_foss.rw.dml.writer.idmlshapewritercontext import IDmlShapeWriterContext
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
else:
    dmlbasicswriter = _lazy_import(globals(), 'dmlbasicswriter', 'aspose.words_foss.rw.dml.writer', 'dmlbasicswriter')
    dmlcolorwriter = _lazy_import(globals(), 'dmlcolorwriter', 'aspose.words_foss.rw.dml.writer', 'dmlcolorwriter')
    dmlenum = _lazy_import(globals(), 'dmlenum', 'aspose.words_foss.model.drawing.core.dml', 'dmlenum')
    dmlextensionlistwriter = _lazy_import(globals(), 'dmlextensionlistwriter', 'aspose.words_foss.rw.dml.writer', 'dmlextensionlistwriter')
    dmlnamespaceutil = _lazy_import(globals(), 'dmlnamespaceutil', 'aspose.words_foss.rw.dml.writer', 'dmlnamespaceutil')
    dmlpercentageutil = _lazy_import(globals(), 'dmlpercentageutil', 'aspose.words_foss.model.drawing.core.dml', 'dmlpercentageutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')


def write_bevel(prefix: str, elementName: str, bevel: DmlBevel, builder: NrxXmlBuilder) -> None:
    if bevel is None:
        return

    tag_name = f"{prefix}:{elementName}"

    builder.start_element(tag_name)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "w"), bevel.width)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "h"), bevel.height)
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "prst"),
        dmlenum.bevel_preset_type_to_dml(bevel.bevel_preset_type),
    )
    builder.end_element(tag_name)


def write_contour_clr(prefix: str, contourColor: DmlColor, writer: IDmlShapeWriterContext) -> None:
    if contourColor is None:
        return

    tag_name = f"{prefix}:contourClr"

    writer.builder.start_element(tag_name)
    dmlcolorwriter.write(prefix, contourColor, writer)
    writer.builder.end_element(tag_name)


def write_extrusion_color(prefix: str, extrusionColor: DmlColor, writer: IDmlShapeWriterContext) -> None:
    if extrusionColor is None:
        return

    tag_name = f"{prefix}:extrusionClr"

    writer.builder.start_element(tag_name)
    dmlcolorwriter.write(prefix, extrusionColor, writer)
    writer.builder.end_element(tag_name)


@overload
def write_scene_3_d(scene3DProps: DmlScene3DProperties, writer: IDmlShapeWriterContext, isTextEffect: bool, /) -> None: ...
@overload
def write_scene_3_d(prefix: str, scene3DProps: DmlScene3DProperties, writer: IDmlShapeWriterContext, isThemeWriting: bool, /) -> None: ...
def write_scene_3_d(scene3DProps: DmlScene3DProperties | str, writer: IDmlShapeWriterContext | DmlScene3DProperties, isTextEffect: bool | IDmlShapeWriterContext, isThemeWriting: bool = ..., /) -> None:
    if isinstance(scene3DProps, str):
        prefix = scene3DProps
        props = writer
        context = isTextEffect
        theme_writing = isThemeWriting
    else:
        prefix = "w14" if isTextEffect else "a"
        props = scene3DProps
        context = writer
        theme_writing = False

    # Check if we have something to write.
    if props is None:
        return

    # Do not write properties that are inherited from theme for shapes.
    if not theme_writing and props.is_theme:
        return

    tag_name = f"{prefix}:scene3d"

    # Child elements have 'a' prefix.
    if prefix == "dgm":
        prefix = "a"

    builder = context.builder
    builder.start_element(tag_name)

    write_scene_3_d_camera(prefix, props.camera, builder, context.compliance)
    write_scene_3_d_light_rig(prefix, props.light_rig, builder)
    write_scene_3_d_backdrop(prefix, props.backdrop_plane, context)

    dmlextensionlistwriter.write(props.extensions, context)

    builder.end_element(tag_name)


def write_scene_3_d_backdrop(prefix: str, backdropPlane: DmlBackdropPlane, writer: IDmlShapeWriterContext) -> None:
    if backdropPlane is None:
        return

    builder = writer.builder

    tag_name = f"{prefix}:backdrop"

    builder.start_element(tag_name)

    dml_point_3d = backdropPlane.anchor
    dmlbasicswriter.write_xyz(f"{prefix}:anchor", dml_point_3d.x, dml_point_3d.y, dml_point_3d.z, builder)

    dml_point_3d = backdropPlane.normal_vector
    dmlbasicswriter.write_dx_dy_dz(f"{prefix}:norm", dml_point_3d.x, dml_point_3d.y, dml_point_3d.z, builder)

    dml_point_3d = backdropPlane.up_vector
    dmlbasicswriter.write_dx_dy_dz(f"{prefix}:up", dml_point_3d.x, dml_point_3d.y, dml_point_3d.z, builder)

    dmlextensionlistwriter.write(backdropPlane.extensions, writer)

    builder.end_element(tag_name)


def write_scene_3_d_camera(prefix: str, dmlCamera: DmlCamera, builder: NrxXmlBuilder, compliance: OoxmlComplianceCore) -> None:
    is_iso_strict = compliance == OoxmlComplianceCore.IsoStrict
    tag_name = f"{prefix}:camera"

    builder.start_element(tag_name)

    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "prst"),
        dmlenum.preset_camera_type_to_dml(dmlCamera.preset_camera_type),
    )

    # Do not write default value.
    if not mathutil.are_equal(dmlCamera.fov_angle.value_in_degrees, 180.0):
        builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "fov"), dmlCamera.fov_angle.value)

    # Do not write default value.
    if not mathutil.are_equal(dmlCamera.zoom, 1.0):
        builder.write_attribute(
            dmlnamespaceutil.get_attr_name(prefix, "zoom"),
            dmlpercentageutil.to_percent_or_dml_percent(dmlCamera.zoom, is_iso_strict),
        )

    write_scene_3_d_rotation(prefix, dmlCamera.rotation, builder)

    builder.end_element(tag_name)


def write_scene_3_d_light_rig(prefix: str, lightRig: DmlLightRig, builder: NrxXmlBuilder) -> None:
    tag_name = f"{prefix}:lightRig"
    builder.start_element(tag_name)
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "rig"),
        dmlenum.light_rig_type_dml(lightRig.light_rig_type),
    )
    builder.write_attribute(
        dmlnamespaceutil.get_attr_name(prefix, "dir"),
        dmlenum.light_rig_direction_to_dml(lightRig.direction),
    )
    write_scene_3_d_rotation(prefix, lightRig.rotation, builder)
    builder.end_element(tag_name)


def write_scene_3_d_rotation(prefix: str, rotation: DmlRotation3D, builder: NrxXmlBuilder) -> None:
    if rotation is None:
        return

    tag_name = f"{prefix}:rot"

    builder.start_element(tag_name)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "lat"), rotation.latitude.value)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "lon"), rotation.longitude.value)
    builder.write_attribute(dmlnamespaceutil.get_attr_name(prefix, "rev"), rotation.revolution.value)
    builder.end_element(tag_name)


@overload
def write_shape_3_d(shape3DProps: DmlShape3DProperties, writer: IDmlShapeWriterContext, isTextEffect: bool, /) -> None: ...
@overload
def write_shape_3_d(prefix: str, shape3DProps: DmlShape3DProperties, writer: IDmlShapeWriterContext, isThemeWriting: bool, /) -> None: ...
def write_shape_3_d(shape3DProps: DmlShape3DProperties | str, writer: IDmlShapeWriterContext | DmlShape3DProperties, isTextEffect: bool | IDmlShapeWriterContext, isThemeWriting: bool = ..., /) -> None:
    if isinstance(shape3DProps, str):
        prefix = shape3DProps
        props = writer
        context = isTextEffect
        theme_writing = isThemeWriting
    else:
        prefix = "w14" if isTextEffect else "a"
        props = shape3DProps
        context = writer
        theme_writing = False

    # Check if we have something to write.
    if props is None:
        return

    # Do not write properties that are inherited from theme for shapes.
    if not theme_writing and props.is_theme:
        return

    part_tag_name = "props3d" if prefix == "w14" else "sp3d"
    tag_name = f"{prefix}:{part_tag_name}"

    builder = context.builder

    builder.start_element(tag_name)
    builder.write_attribute_if_not_zero(dmlnamespaceutil.get_attr_name(prefix, "extrusionH"), props.extrusion_height)
    builder.write_attribute_if_not_zero(dmlnamespaceutil.get_attr_name(prefix, "contourW"), props.contour_width)
    builder.write_attribute_if_not_default(
        dmlnamespaceutil.get_attr_name(prefix, "prstMaterial"),
        dmlenum.preset_material_to_dml(props.preset_material),
        "warmMatte",
    )
    builder.write_attribute_if_not_zero(dmlnamespaceutil.get_attr_name(prefix, "z"), props.z)

    write_bevel(prefix, "bevelT", props.bevel_top, builder)
    write_bevel(prefix, "bevelB", props.bevel_bottom, builder)
    write_extrusion_color(prefix, props.extrusion_color, context)
    write_contour_clr(prefix, props.contour_color, context)

    dmlextensionlistwriter.write("a", props.extensions, context)

    builder.end_element(tag_name)