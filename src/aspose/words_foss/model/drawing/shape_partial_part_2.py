from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.handle import Handle
    from aspose.words_foss.model.drawing.core.shadowtypecore import ShadowTypeCore
    from aspose.words_foss.model.drawing.core.threedrendermode import ThreeDRenderMode
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    ShadowTypeCore = _lazy_import(globals(), 'ShadowTypeCore', 'aspose.words_foss.model.drawing.core.shadowtypecore', 'ShadowTypeCore')
    ThreeDRenderMode = _lazy_import(globals(), 'ThreeDRenderMode', 'aspose.words_foss.model.drawing.core.threedrendermode', 'ThreeDRenderMode')


class Shape_partial_part_2:
    @property
    def extrusion_back_depth(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDExtrudeBackward))

    @property
    def extrusion_color(self) -> DrColor:
        return self.fetch_shape_attr_internal(shapeattr.TDExtrusionColor)

    @property
    def extrusion_enabled(self) -> bool:
        return self.graphic_data.extrusion_enabled

    @property
    def extrusion_fore_depth(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDExtrudeForward))

    @property
    def extrusion_skew_angle(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDSkewAngle))

    @property
    def handles(self) -> list[Handle]:
        return self.fetch_shape_attr_internal(shapeattr.GeometryHandles)

    @property
    def is_parallel_extrusion(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.TDParallel))

    @property
    def render_mode(self) -> ThreeDRenderMode:
        return ThreeDRenderMode(self.fetch_shape_attr_internal(shapeattr.TDRenderMode))

    @property
    def shadow_origin_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowOriginX))

    @property
    def shadow_origin_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowOriginY))

    @property
    def shadow_perspective_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowPerspectiveX))

    @property
    def shadow_perspective_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.ShadowPerspectiveY))

    @property
    def shadow_type_core(self) -> ShadowTypeCore:
        return ShadowTypeCore(self.fetch_shape_attr_internal(shapeattr.ShadowType))

    @property
    def should_update_relative_size_considering_extrusion(self) -> bool:
        return bool((self.width_percent is not None or self.height_percent is not None) and self.extrusion_enabled)

    @property
    def td_ambient_intensity(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDAmbientIntensity))

    @property
    def td_diffuse_amount(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDDiffuseAmount))

    @property
    def td_light_1_harsh(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.TDKeyHarsh))

    @property
    def td_light_1_intensity(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDKeyIntensity))

    @property
    def td_light_1_position_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDKeyX))

    @property
    def td_light_1_position_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDKeyY))

    @property
    def td_light_1_position_z(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDKeyZ))

    @property
    def td_light_2_harsh(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.TDFillHarsh))

    @property
    def td_light_2_intensity(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDFillIntensity))

    @property
    def td_light_2_position_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDFillX))

    @property
    def td_light_2_position_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDFillY))

    @property
    def td_light_2_position_z(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDFillZ))

    @property
    def td_metallic(self) -> bool:
        return bool(self.fetch_shape_attr_internal(shapeattr.TDMetallic))

    @property
    def td_rotation_angle_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDRotationAngleX))

    @property
    def td_rotation_angle_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDRotationAngleY))

    @property
    def td_specular_amount(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDSpecularAmount))

    @property
    def viewpoint_origin_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDOriginX))

    @property
    def viewpoint_origin_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDOriginY))

    @property
    def viewpoint_x(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDViewpointX))

    @property
    def viewpoint_y(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDViewpointY))

    @property
    def viewpoint_z(self) -> int:
        return int(self.fetch_shape_attr_internal(shapeattr.TDViewpointZ))