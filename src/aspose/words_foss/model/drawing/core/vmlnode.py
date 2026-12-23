from __future__ import annotations
from aspose.words_foss.model.drawing.core.vmlnode_partial_part_1 import VmlNode_partial_part_1
from dotnet.drawing import Color
from aspose.words_foss.model.drawing.core.graphic import Graphic
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing.adjustmentcollection import AdjustmentCollection
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.horizontalrule import HorizontalRule
    from aspose.words_foss.model.drawing.ole.oleformat import OleFormat
    from aspose.words_foss.model.drawing.shadowtype import ShadowType
    from aspose.words_foss.model.drawing.core.shadowtypecore import ShadowTypeCore
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.model.drawing.textpath import TextPath
else:
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    HorizontalRule = _lazy_import(globals(), 'HorizontalRule', 'aspose.words_foss.model.drawing.core.horizontalrule', 'HorizontalRule')
    OleFormat = _lazy_import(globals(), 'OleFormat', 'aspose.words_foss.model.drawing.ole.oleformat', 'OleFormat')
    ShadowType = _lazy_import(globals(), 'ShadowType', 'aspose.words_foss.model.drawing.shadowtype', 'ShadowType')
    ShadowTypeCore = _lazy_import(globals(), 'ShadowTypeCore', 'aspose.words_foss.model.drawing.core.shadowtypecore', 'ShadowTypeCore')
    TextPath = _lazy_import(globals(), 'TextPath', 'aspose.words_foss.model.drawing.textpath', 'TextPath')


class VmlNode(VmlNode_partial_part_1, Graphic):
    __shape_type_vml_presets: dict[ShadowType, list[object]] = None

    def __init__(self, shape: ShapeBase) -> None:
        super().__init__()
        self._shape = shape
        self.__ole_format_cache: OleFormat = None
        self.__horizontal_rule_cache: HorizontalRule = None
        self.__text_path_cache: TextPath = None
        self.__adjustments: AdjustmentCollection = None

    @property
    def aspect_ratio_locked(self) -> bool:
        top_level_shape = self._shape.get_top_level_parent_shape()
        # WORDSNET-13812 Returns direct or inherited from shape type LockAspectRatio value.
        return bool(top_level_shape.fetch_shape_attr_internal(shapeattr.LockAspectRatio))

    @aspect_ratio_locked.setter
    def aspect_ratio_locked(self, value: bool) -> None:
        self._shape.set_shape_attr_internal(shapeattr.LockAspectRatio, value)

    @property
    def coord_origin_x(self) -> int:
        return int(self._shape.fetch_shape_attr_internal(shapeattr.CoordOriginX))

    @coord_origin_x.setter
    def coord_origin_x(self, value: int) -> None:
        self._shape.set_shape_attr_internal(shapeattr.CoordOriginX, value)

    @property
    def coord_origin_y(self) -> int:
        return int(self._shape.fetch_shape_attr_internal(shapeattr.CoordOriginY))

    @coord_origin_y.setter
    def coord_origin_y(self, value: int) -> None:
        self._shape.set_shape_attr_internal(shapeattr.CoordOriginY, value)

    @property
    def horizontal_rule(self) -> HorizontalRule:
        if self.__horizontal_rule_cache is None:
            self.__horizontal_rule_cache = HorizontalRule(self._shape)
        return self.__horizontal_rule_cache

    @property
    def ole_format(self) -> OleFormat:
        if not self._shape.is_ole:
            return None

        if self.__ole_format_cache is None:
            self.__ole_format_cache = OleFormat(self._shape)

        return self.__ole_format_cache

    def remove_shadow(self) -> None:
        for key in (
            shapeattr.ShadowOn,
            shapeattr.ShadowType,
            shapeattr.ShadowColor,
            shapeattr.ShadowHighlight,
            shapeattr.ImageDblCrMod,
            shapeattr.ShadowOpacity,
            shapeattr.ShadowOffsetX,
            shapeattr.ShadowOffsetY,
            shapeattr.ShadowOriginX,
            shapeattr.ShadowOriginY,
            shapeattr.ShadowScaleXtoX,
            shapeattr.ShadowScaleXtoY,
            shapeattr.ShadowScaleYtoX,
            shapeattr.ShadowScaleYtoY,
            shapeattr.ShadowSecondOffsetX,
            shapeattr.ShadowSecondOffsetY,
            shapeattr.ShadowPerspectiveX,
            shapeattr.ShadowPerspectiveY,
        ):
            self._shape.shape_pr.remove(key)

    def set_attr_safe(self, key: int, value: object) -> None:
        if value is None:
            self._shape.shape_pr.remove(key)
        else:
            self._shape.shape_pr[key] = value

    @property
    def shadow_color(self) -> Color:
        color = self._shape.shape_pr[shapeattr.ShadowColor]
        if color is None:
            return Color.from_argb(255, 0, 0, 0)

        dr_color: DrColor = color
        opacity = self._shape.shape_pr[shapeattr.ShadowOpacity]
        if opacity is not None:
            alpha = round(int(opacity) * 255 / 65535.0)
            dr_color = DrColor.from_argb(alpha, dr_color.r, dr_color.g, dr_color.b)

        return dr_color.to_native_color()

    @shadow_color.setter
    def shadow_color(self, value: Color) -> None:
        self._shape.set_shape_attr_internal(shapeattr.ShadowColor, DrColor.from_native_color(value))

    @property
    def shadow_enabled(self) -> bool:
        return bool(self._shape.fetch_shape_attr_internal(shapeattr.ShadowOn))

    @property
    def shadow_transparency(self) -> float:
        opacity = self._shape.shape_pr[shapeattr.ShadowOpacity]
        if opacity is None:
            return 0.0

        return 1.0 - int(opacity) / 65535.0

    @shadow_transparency.setter
    def shadow_transparency(self, value: float) -> None:
        argumentutil.check_range_inclusive(value, 0.0, 1.0, "Shadow.Transparency")

        opacity = round((1 - value) * 65535)
        self._shape.set_shape_attr_internal(shapeattr.ShadowOpacity, opacity)

    @property
    def shadow_type(self) -> ShadowType:
        shape_pr = self._shape.shape_pr
        if (
            shape_pr[shapeattr.ShadowOn] is None
            or not bool(shape_pr[shapeattr.ShadowOn])
            or shape_pr[shapeattr.ShadowScaleXtoY] is not None
            or shape_pr[shapeattr.ShadowPerspectiveX] is not None
        ):
            return ShadowType.ShadowMixed

        for shadow_type, defaults in self.shape_type_vml_defaults().items():
            if (
                shape_pr[shapeattr.ShadowType] == defaults[0]
                and shape_pr[shapeattr.ShadowHighlight] == defaults[1]
                and shape_pr[shapeattr.ImageDblCrMod] == defaults[2]
                and shape_pr[shapeattr.ShadowOffsetX] == defaults[4]
                and shape_pr[shapeattr.ShadowOffsetY] == defaults[5]
                and shape_pr[shapeattr.ShadowScaleXtoX] == defaults[6]
                and shape_pr[shapeattr.ShadowSecondOffsetX] == defaults[7]
                and shape_pr[shapeattr.ShadowSecondOffsetY] == defaults[8]
                and shape_pr[shapeattr.ShadowScaleYtoX] == defaults[9]
                and shape_pr[shapeattr.ShadowScaleYtoY] == defaults[10]
                and shape_pr[shapeattr.ShadowOriginX] == defaults[11]
                and shape_pr[shapeattr.ShadowOriginY] == defaults[12]
                and shape_pr[shapeattr.ShadowPerspectiveY] == defaults[13]
            ):
                return shadow_type

        return ShadowType.ShadowMixed

    @shadow_type.setter
    def shadow_type(self, value: ShadowType) -> None:
        presets = self.shape_type_vml_defaults()
        if value not in presets:
            return

        defaults = presets[value]

        shape_pr = self._shape.shape_pr
        shape_pr[shapeattr.ShadowOn] = True
        self.set_attr_safe(shapeattr.ShadowType, defaults[0])
        self.set_attr_safe(shapeattr.ShadowHighlight, defaults[1])
        self.set_attr_safe(shapeattr.ImageDblCrMod, defaults[2])
        self.set_attr_safe(shapeattr.ShadowOpacity, defaults[3])
        self.set_attr_safe(shapeattr.ShadowOffsetX, defaults[4])
        self.set_attr_safe(shapeattr.ShadowOffsetY, defaults[5])
        self.set_attr_safe(shapeattr.ShadowScaleXtoX, defaults[6])
        self.set_attr_safe(shapeattr.ShadowSecondOffsetX, defaults[7])
        self.set_attr_safe(shapeattr.ShadowSecondOffsetY, defaults[8])
        self.set_attr_safe(shapeattr.ShadowScaleYtoX, defaults[9])
        self.set_attr_safe(shapeattr.ShadowScaleYtoY, defaults[10])
        self.set_attr_safe(shapeattr.ShadowOriginX, defaults[11])
        self.set_attr_safe(shapeattr.ShadowOriginY, defaults[12])
        self.set_attr_safe(shapeattr.ShadowPerspectiveY, defaults[13])

    @staticmethod
    def shape_type_vml_defaults() -> dict[ShadowType, list[object]]:
        if VmlNode.__shape_type_vml_presets is None:
            presets: dict[ShadowType, list[object]] = {}
            VmlNode.__shape_type_vml_presets = presets

            presets[ShadowType.Shadow1] = [None, None, None, 32768, -76200, -76200, None, None, None, None, None, None, None, None]
            presets[ShadowType.Shadow2] = [None, None, None, 32768, 76200, -76200, None, None, None, None, None, None, None, None]
            presets[ShadowType.Shadow3] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, 56756, 32768, None, 32768, None]
            presets[ShadowType.Shadow4] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, -56756, 32768, None, 32768, None]
            presets[ShadowType.Shadow5] = [None, None, None, 32768, -76200, 76200, None, None, None, None, None, None, None, None]
            presets[ShadowType.Shadow6] = [None, None, None, 32768, 76200, 76200, None, None, None, None, None, None, None, None]
            presets[ShadowType.Shadow7] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, 56756, -32768, None, 32768, None]
            presets[ShadowType.Shadow8] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, -56756, -32768, None, 32768, None]
            presets[ShadowType.Shadow9] = [ShadowTypeCore.Rich, None, None, 32768, -76200, -76200, 49152, None, None, None, 49152, -32768, -32768, None]
            presets[ShadowType.Shadow10] = [ShadowTypeCore.Rich, None, None, 32768, -76200, -76200, 81920, None, None, None, 81920, 32768, 32768, None]
            presets[ShadowType.Shadow11] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, 92680, None, -32768, 32768, -16]
            presets[ShadowType.Shadow12] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, -92680, None, 32768, 32768, -16]
            presets[ShadowType.Shadow13] = [
                ShadowTypeCore.Double,
                DrColor.from_argb(0xEF, 0xF3, 0x03, 0x66),
                None, 32768, -38100, -38100, None, -76200, -76200, None, None, None, None, None,
            ]
            presets[ShadowType.Shadow14] = [None, None, None, 32768, None, None, None, None, None, None, None, None, None, None]
            presets[ShadowType.Shadow15] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, 92680, -65536, -32768, 32768, -16]
            presets[ShadowType.Shadow16] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, -92680, -65536, 32768, 32768, -16]
            presets[ShadowType.Shadow17] = [
                ShadowTypeCore.EmbossOrEngrave,
                DrColor.from_argb(0xEF, 0xF3, 0x03, 0x66),
                DrColor.from_argb(0xEF, 0xF3, 0x03, 0x33),
                32768, 12700, 12700, None, -12700, -12700, None, None, None, None, None,
            ]
            presets[ShadowType.Shadow18] = [
                ShadowTypeCore.EmbossOrEngrave,
                DrColor.from_argb(0xEF, 0xF3, 0x03, 0x66),
                DrColor.from_argb(0xEF, 0xF3, 0x03, 0x33),
                32768, -12700, -12700, None, 12700, 12700, None, None, None, None, None,
            ]
            presets[ShadowType.Shadow19] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, None, 32768, None, 32768, -8]
            presets[ShadowType.Shadow20] = [ShadowTypeCore.Rich, None, None, 32768, 0, 0, None, None, None, None, -65536, None, 32768, None]
            presets[ShadowType.Shadow21] = [None, None, None, 26214, 26941, 26941, None, None, None, None, None, -32768, -32768, None]
            presets[ShadowType.Shadow22] = [None, None, None, 26214, 0, 38100, None, None, None, None, None, None, -32768, None]
            presets[ShadowType.Shadow23] = [None, None, None, 26214, -26941, 26941, None, None, None, None, None, 32768, -32768, None]
            presets[ShadowType.Shadow24] = [None, None, None, 26214, 38100, 0, None, None, None, None, None, -32768, None, None]
            presets[ShadowType.Shadow25] = [None, None, None, 26214, 0, 0, 66847, None, None, None, 66847, None, None, None]
            presets[ShadowType.Shadow26] = [None, None, None, 26214, -38100, 0, None, None, None, None, None, 32768, None, None]
            presets[ShadowType.Shadow27] = [None, None, None, 26214, 26941, -26941, None, None, None, None, None, -32768, 32768, None]
            presets[ShadowType.Shadow28] = [None, None, None, 26214, 0, -38100, None, None, None, None, None, None, 32768, None]
            presets[ShadowType.Shadow29] = [None, None, None, 26214, -26941, -26941, None, None, None, None, None, 32768, 32768, None]
            presets[ShadowType.Shadow39] = [ShadowTypeCore.Rich, None, None, 13107, 0, 0, None, None, None, 23853, 15073, 32768, 32768, None]
            presets[ShadowType.Shadow40] = [ShadowTypeCore.Rich, None, None, 13107, 0, 0, None, None, None, -23853, 15073, -32768, 32768, None]
            presets[ShadowType.Shadow41] = [ShadowTypeCore.Rich, None, None, 9830, 0, 317500, 58982, None, None, None, -12452, None, 32768, None]
            presets[ShadowType.Shadow42] = [ShadowTypeCore.Rich, None, None, 13107, -8980, 8980, None, None, None, 15540, -15073, 32768, 32768, None]
            presets[ShadowType.Shadow43] = [ShadowTypeCore.Rich, None, None, 13107, 8980, 8980, None, None, None, -15540, -15073, -32768, 32768, None]

        return VmlNode.__shape_type_vml_presets

    @property
    def text_path(self) -> TextPath:
        if self.__text_path_cache is None:
            self.__text_path_cache = TextPath(self._shape)
        return self.__text_path_cache