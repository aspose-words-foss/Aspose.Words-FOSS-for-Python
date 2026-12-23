from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.crypto import hashutil
    from aspose.foundation.skia.images.pal.bitmappal import BitmapPal
    from aspose.foundation.skia.system.drawing.drawing2d.hatchstyle import HatchStyle
    from aspose.words_foss.model.drawing.core.callouttype import CalloutType
    from aspose.words_foss.model.drawing.core.connectortype import ConnectorType
    from aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock import DmlLock
    from aspose.words_foss.model.drawing.core.editas import EditAs
    from aspose.words_foss.model.drawing.core.filldimensiontype import FillDimensionType
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.fliporientation import FlipOrientation
    from aspose.words_foss.model.drawing.layoutflow import LayoutFlow
    from aspose.words_foss.model.drawing.core.linefilltype import LineFillType
    from aspose.words_foss.model.drawing.core.pathtype import PathType
    from aspose.words_foss.model.drawing.patterntype import PatternType
    from aspose.words_foss.model.drawing.core.planetype import PlaneType
    from aspose.words_foss.model.drawing.core.shadowtypecore import ShadowTypeCore
    from aspose.words_foss.model.drawing.textboxanchor import TextBoxAnchor
    from aspose.words_foss.model.drawing.textboxwrapmode import TextBoxWrapMode
    from aspose.words_foss.model.drawing.core.threedrendermode import ThreeDRenderMode
    from aspose.words_foss.model.drawing.wrapside import WrapSide
    from aspose.words_foss.model.drawing.wraptype import WrapType
else:
    hashutil = _lazy_import(globals(), 'hashutil', 'aspose.foundation.crypto', 'hashutil')
    BitmapPal = _lazy_import(globals(), 'BitmapPal', 'aspose.foundation.skia.images.pal.bitmappal', 'BitmapPal')
    HatchStyle = _lazy_import(globals(), 'HatchStyle', 'aspose.foundation.skia.system.drawing.drawing2d.hatchstyle', 'HatchStyle')
    CalloutType = _lazy_import(globals(), 'CalloutType', 'aspose.words_foss.model.drawing.core.callouttype', 'CalloutType')
    ConnectorType = _lazy_import(globals(), 'ConnectorType', 'aspose.words_foss.model.drawing.core.connectortype', 'ConnectorType')
    DmlLock = _lazy_import(globals(), 'DmlLock', 'aspose.words_foss.model.drawing.core.dml.nonvisualproperties.dmllock', 'DmlLock')
    EditAs = _lazy_import(globals(), 'EditAs', 'aspose.words_foss.model.drawing.core.editas', 'EditAs')
    FillDimensionType = _lazy_import(globals(), 'FillDimensionType', 'aspose.words_foss.model.drawing.core.filldimensiontype', 'FillDimensionType')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    FlipOrientation = _lazy_import(globals(), 'FlipOrientation', 'aspose.words_foss.model.drawing.fliporientation', 'FlipOrientation')
    LayoutFlow = _lazy_import(globals(), 'LayoutFlow', 'aspose.words_foss.model.drawing.layoutflow', 'LayoutFlow')
    LineFillType = _lazy_import(globals(), 'LineFillType', 'aspose.words_foss.model.drawing.core.linefilltype', 'LineFillType')
    PathType = _lazy_import(globals(), 'PathType', 'aspose.words_foss.model.drawing.core.pathtype', 'PathType')
    PlaneType = _lazy_import(globals(), 'PlaneType', 'aspose.words_foss.model.drawing.core.planetype', 'PlaneType')
    ShadowTypeCore = _lazy_import(globals(), 'ShadowTypeCore', 'aspose.words_foss.model.drawing.core.shadowtypecore', 'ShadowTypeCore')
    TextBoxAnchor = _lazy_import(globals(), 'TextBoxAnchor', 'aspose.words_foss.model.drawing.textboxanchor', 'TextBoxAnchor')
    TextBoxWrapMode = _lazy_import(globals(), 'TextBoxWrapMode', 'aspose.words_foss.model.drawing.textboxwrapmode', 'TextBoxWrapMode')
    ThreeDRenderMode = _lazy_import(globals(), 'ThreeDRenderMode', 'aspose.words_foss.model.drawing.core.threedrendermode', 'ThreeDRenderMode')
    WrapSide = _lazy_import(globals(), 'WrapSide', 'aspose.words_foss.model.drawing.wrapside', 'WrapSide')
    WrapType = _lazy_import(globals(), 'WrapType', 'aspose.words_foss.model.drawing.wraptype', 'WrapType')


def add_to_fill_map(fName: str, hStyle: HatchStyle, hash: int) -> None:
    from aspose.words_foss.rw.vml import vmlenum

    if fName.lower() != vmlenum.__l_grid_fill_name:
        vmlenum.__vml_hatch_style_map.add_entry(fName, int(hStyle))

    if hash != 0:
        vmlenum.__vml_fill_blip_name_map.add_entry(fName, hash)


def callout_type_to_vml(value: CalloutType) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__callout_type_map.get_value(int(value), "")


def connector_type_to_vml(value: ConnectorType) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__connector_type_map.get_value(int(value), "")


def dz_type_to_vml(value: FillDimensionType) -> str:
    if value == FillDimensionType.FixedRatioEnlarge:
        return "atLeast"
    if value == FillDimensionType.FixedAspect:
        return "atMost"
    return ""


def edit_as_to_vml(value: EditAs) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__edit_as_map.get_value(int(value), "")


def fill_type_to_vml(value: FillTypeCore) -> str:
    # We don't use EnumUtil here, because the relationship is not one-to-one.
    if value == FillTypeCore.Solid:
        return "solid"
    if value == FillTypeCore.ShadeShape or value == FillTypeCore.ShadeCenter:
        return "gradientRadial"
    if (
        value == FillTypeCore.ShadeScale
        or value == FillTypeCore.ShadeUnscale
        # WORDSNET-18702 The analogue of FillType.Shade in VML is fill type 'gradient'.
        or value == FillTypeCore.Shade
    ):
        return "gradient"
    if value == FillTypeCore.Pattern:
        return "pattern"
    if value == FillTypeCore.Picture:
        return "frame"
    if value == FillTypeCore.Texture:
        return "tile"
    return ""


def flip_orientation_to_vml(value: FlipOrientation) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__flip_orientation_map.get_value(int(value), "")


def get_hatch_style(binData: list[int]) -> HatchStyle:
    from aspose.words_foss.rw.vml import vmlenum

    if binData is None:
        return HatchStyle.Min

    # Use colors of the bitonal image to determine hatch style.
    with BitmapPal(binData) as bitmap:
        pixels = bitmap.get_pixels(True)

    # alexnosk: In netstandard, .net and mono different algorithms are used to calculate hash code of Guid.
    # This leads into different key values. To fix this use code from .NET to calculate hash code of Guid.
    hash_ = hashutil.get_sha_512_hash(pixels.color_values).get_hash_code()
    fill_name = vmlenum.__vml_fill_blip_name_map.get_value(hash_, "").lower()

    if fill_name == vmlenum.__l_grid_fill_name:
        return HatchStyle.LargeGrid

    return HatchStyle(
        vmlenum.__vml_hatch_style_map.get_value(fill_name, int(HatchStyle.Min))
    )


def get_pattern_type(binData: list[int]) -> PatternType:
    from aspose.words_foss.model.drawing.core import fillutil

    style = get_hatch_style(binData)
    return fillutil.hatch_style_to_pattern_type(style)


def hatch_style_to_vml(value: HatchStyle) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    if value == HatchStyle.LargeGrid:
        return vmlenum.__l_grid_fill_name

    return vmlenum.__vml_hatch_style_map.get_value(int(value), "")


def layout_flow_to_vml(value: LayoutFlow) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__layout_flow_map.get_value(int(value), "")


def line_fill_type_to_vml(value: LineFillType) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__line_fill_type_map.get_value(int(value), "")


def path_type_to_vml(value: PathType) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__path_type_map.get_value(int(value), "")


def plane_type_to_vml(value: PlaneType) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__plane_type_map.get_value(int(value), "")


def shadow_type_to_vml(value: ShadowTypeCore) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__shadow_type_map.get_value(int(value), "")


def textbox_anchor_to_vml(value: TextBoxAnchor) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__textbox_anchor_map.get_value(int(value), "")


def textbox_wrap_mode_to_vml(value: TextBoxWrapMode) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__textbox_wrap_mode_map.get_value(int(value), "")


def three_d_render_mode_to_vml(value: ThreeDRenderMode) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__three_d_render_mode_map.get_value(int(value), "")


def vml_to_callout_type(value: str) -> CalloutType:
    from aspose.words_foss.rw.vml import vmlenum

    return CalloutType(
        vmlenum.__callout_type_map.get_value(value, int(CalloutType.OneSegment))
    )


def vml_to_connector_type(value: str) -> ConnectorType:
    from aspose.words_foss.rw.vml import vmlenum

    return ConnectorType(
        vmlenum.__connector_type_map.get_value(value, int(ConnectorType.None_))
    )


def vml_to_dml_lock(lockKey: int) -> DmlLock:
    from aspose.words_foss.rw.vml import vmlenum

    return DmlLock(
        vmlenum.__locks_map.get_value_direct(lockKey, int(DmlLock.NoChangeAspect))
    )


def vml_to_dz_type(value: str) -> FillDimensionType:
    if value == "atLeast":
        return FillDimensionType.FixedRatioEnlarge
    if value == "atMost":
        return FillDimensionType.FixedAspect
    return FillDimensionType.Default


def vml_to_edit_as(value: str) -> EditAs:
    from aspose.words_foss.rw.vml import vmlenum

    return EditAs(vmlenum.__edit_as_map.get_value(value, int(EditAs.Group)))


def vml_to_fill_type(value: str) -> FillTypeCore:
    # We don't use EnumUtil here, because the relationship is not one-to-one.
    if value == "solid":
        return FillTypeCore.Solid
    if value == "gradientRadial":
        # Can also be ShadeCenter, to find out additionally check o:fill child of v:fill element.
        return FillTypeCore.ShadeShape
    if value == "gradient":
        # andrnosk: WORDSNET-4146 Can also be ShadeUnscale, to find out additionally check o:fill child of v:fill element.
        return FillTypeCore.ShadeScale
    if value == "pattern":
        return FillTypeCore.Pattern
    if value == "frame":
        return FillTypeCore.Picture
    if value == "tile":
        return FillTypeCore.Texture
    return FillTypeCore.Solid


def vml_to_flip_orientation(value: str) -> FlipOrientation:
    from aspose.words_foss.rw.vml import vmlenum

    return FlipOrientation(
        vmlenum.__flip_orientation_map.get_value(value, int(FlipOrientation.None_))
    )


def vml_to_layout_flow(value: str) -> LayoutFlow:
    from aspose.words_foss.rw.vml import vmlenum

    return LayoutFlow(
        vmlenum.__layout_flow_map.get_value(value, int(LayoutFlow.Horizontal))
    )


def vml_to_line_fill_type(value: str) -> LineFillType:
    from aspose.words_foss.rw.vml import vmlenum

    return LineFillType(
        vmlenum.__line_fill_type_map.get_value(value, int(LineFillType.Solid))
    )


def vml_to_path_type(value: str) -> PathType:
    from aspose.words_foss.rw.vml import vmlenum

    return PathType(
        vmlenum.__path_type_map.get_value(value, int(PathType.Unknown))
    )


def vml_to_plane_type(value: str) -> PlaneType:
    from aspose.words_foss.rw.vml import vmlenum

    return PlaneType(
        vmlenum.__plane_type_map.get_value(value, int(PlaneType.XY))
    )


def vml_to_shadow_type(value: str) -> ShadowTypeCore:
    from aspose.words_foss.rw.vml import vmlenum

    return ShadowTypeCore(
        vmlenum.__shadow_type_map.get_value(value, int(ShadowTypeCore.Offset))
    )


def vml_to_textbox_anchor(value: str) -> TextBoxAnchor:
    from aspose.words_foss.rw.vml import vmlenum

    return TextBoxAnchor(
        vmlenum.__textbox_anchor_map.get_value(value, int(TextBoxAnchor.Top))
    )


def vml_to_textbox_wrap_mode(value: str) -> TextBoxWrapMode:
    from aspose.words_foss.rw.vml import vmlenum

    # WORDSNET-10078.
    # TextBoxWrapMode.Square seems to be the default value for MW.
    return TextBoxWrapMode(
        vmlenum.__textbox_wrap_mode_map.get_value(value, int(TextBoxWrapMode.Square))
    )


def vml_to_three_d_render_mode(value: str) -> ThreeDRenderMode:
    from aspose.words_foss.rw.vml import vmlenum

    return ThreeDRenderMode(
        vmlenum.__three_d_render_mode_map.get_value(
            value, int(ThreeDRenderMode.FullRender)
        )
    )


def vml_to_wrap_side(value: str) -> WrapSide:
    from aspose.words_foss.rw.vml import vmlenum

    return WrapSide(vmlenum.__wrap_side_map.get_value(value, int(WrapSide.Both)))


def vml_to_wrap_type(value: str) -> WrapType:
    from aspose.words_foss.rw.vml import vmlenum

    return WrapType(vmlenum.__wrap_type_map.get_value(value, int(WrapType.None_)))


def wrap_side_to_vml(value: WrapSide) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    return vmlenum.__wrap_side_map.get_value(int(value), "")


def wrap_type_to_vml(value: WrapType) -> str:
    from aspose.words_foss.rw.vml import vmlenum

    # WrapType.None and WrapType.Inline are specified via the shape "position".
    if value == WrapType.None_ or value == WrapType.Inline:
        return ""
    return vmlenum.__wrap_type_map.get_value(int(value), "")