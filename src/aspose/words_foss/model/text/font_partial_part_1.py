from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.borders.bordertype import BorderType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfill import DmlFill
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
    from dotnet.collections import SortedList
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.ifill import IFill
else:
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    DmlFill = _lazy_import(globals(), 'DmlFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfill', 'DmlFill')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    DmlGradientFill = _lazy_import(globals(), 'DmlGradientFill', 'aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill', 'DmlGradientFill')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.gradientstopcollection import GradientStopCollection


class Font_partial_part_1:
    def create_solid_fill(self) -> DmlFill:
        solid_fill = DmlSolidFill()
        self._Font__parent.set_run_attr(fontattr.EffectFill, solid_fill)

        solid_fill.parent = self

        return solid_fill

    @property
    def fill_type(self) -> FillTypeCore:
        fill = self.get_fill(False)
        if fill is None:
            return FillTypeCore.Solid

        return fill.fill_type

    @property
    def fillable_back_tint_and_shade(self) -> float:
        return 0.0

    @fillable_back_tint_and_shade.setter
    def fillable_back_tint_and_shade(self, value: float) -> None:
        raise InvalidOperationException("Cannot apply BackTintAndShade to this Fill.")

    @property
    def fillable_image_bytes(self) -> list[int]:
        # There can be only Solid, Gradient and NoFill fills in text effects, so there cannot be any image.
        return None

    @property
    def fillable_visible(self) -> bool:
        fill = self.get_fill(False)
        if fill is None:
            return True

        return fill.on

    @fillable_visible.setter
    def fillable_visible(self, value: bool) -> None:
        fill = self.get_fill(True)
        fill.on = value

    def get_direct_border_attr(self, key: int) -> object:
        return self._Font__parent.get_direct_run_attr(key)

    def get_fill(self, isAllowAutoCreate: bool) -> DmlFill:
        value = self._Font__parent.get_direct_run_attr(fontattr.EffectFill)
        if value is None:
            return self.create_solid_fill() if isAllowAutoCreate else None

        value.parent = self
        return value

    @property
    def gradient_angle(self) -> float:
        fill = self.get_fill(False)
        if fill is None:
            return 0.0

        return fill.angle

    @gradient_angle.setter
    def gradient_angle(self, value: float) -> None:
        fill = self.get_fill(False)
        if fill is not None:
            fill.angle = value

    @property
    def gradient_stops(self) -> 'GradientStopCollection':
        from aspose.words_foss.model.text.font import Font

        fill = self.get_fill(False)
        if not isinstance(fill, DmlGradientFill):
            raise InvalidOperationException(Font._Font__invalid_action)

        return fill.gradient_stop_collection

    @property
    def old_on(self) -> bool:
        return self.fillable_visible

    @old_on.setter
    def old_on(self, value: bool) -> None:
        self.fillable_visible = value

    @property
    def possible_border_keys(self) -> SortedList[BorderType, int]:
        return None

    @property
    def rotate_with_object(self) -> bool:
        raise InvalidOperationException(DmlFill.MsgInvalidAction)

    @rotate_with_object.setter
    def rotate_with_object(self, value: bool) -> None:
        raise InvalidOperationException(DmlFill.MsgInvalidAction)

    def set_fill(self, fill: IFill) -> None:
        dml_fill = fill if isinstance(fill, DmlFill) else None
        if (dml_fill is None) or (
            (dml_fill.dml_fill_type != DmlFillType.SolidFill)
            and (dml_fill.dml_fill_type != DmlFillType.GradientFill)
            and (dml_fill.dml_fill_type != DmlFillType.NoFill)
        ):
            raise InvalidOperationException("Invalid fill type for this object.")

        dml_fill.parent = self
        self._Font__parent.set_run_attr(fontattr.EffectFill, dml_fill)

    def set_image(self, imageBytes: list[int]) -> None:
        raise InvalidOperationException("SetImage cannot be applied to Font.")