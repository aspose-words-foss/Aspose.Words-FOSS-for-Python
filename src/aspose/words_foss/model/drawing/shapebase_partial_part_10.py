from __future__ import annotations

from typing import TYPE_CHECKING, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.drawing import SizeF
    from aspose.foundation.base import convertutilcore
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing import relativehorizontalsize
    from aspose.words_foss.model.drawing import relativeverticalsize
    from aspose.words_foss.model.drawing.core import shapeattr
    from aspose.words_foss.model.drawing import shapemarkuplanguage
else:
    SizeF = _lazy_import(globals(), 'SizeF', 'dotnet.drawing', 'SizeF')
    convertutilcore = _lazy_import(globals(), 'convertutilcore', 'aspose.foundation.base', 'convertutilcore')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    relativehorizontalsize = _lazy_import(globals(), 'relativehorizontalsize', 'aspose.words_foss.model.drawing', 'relativehorizontalsize')
    relativeverticalsize = _lazy_import(globals(), 'relativeverticalsize', 'aspose.words_foss.model.drawing', 'relativeverticalsize')
    shapeattr = _lazy_import(globals(), 'shapeattr', 'aspose.words_foss.model.drawing.core', 'shapeattr')
    shapemarkuplanguage = _lazy_import(globals(), 'shapemarkuplanguage', 'aspose.words_foss.model.drawing', 'shapemarkuplanguage')

if TYPE_CHECKING:
    from aspose.words_foss.model.sections.pagesetup import PageSetup
    from aspose.words_foss.model.drawing.sized import SizeD


class ShapeBase_partial_part_10:
    @property
    def bounds_for_relative_size(self) -> SizeF:
        return self._ShapeBase__bounds_for_relative_size

    @property
    def fillable_visible(self) -> bool:
        return self.fill_core.on

    @fillable_visible.setter
    def fillable_visible(self, value: bool) -> None:
        self.fill_core.on = value

    @property
    def is_percent_width_inapplicable(self) -> bool:
        raise NotImplementedError

    def make_size_valid(self) -> None:
        self.validate_zero_size_shape()

        self.set_width_safe(self.width)
        self.set_height_safe(self.height)

    @property
    def old_on(self) -> bool:
        return self.fill_core.on

    @old_on.setter
    def old_on(self, value: bool) -> None:
        self.fill_core.on = value

    def set_height_safe(self, value: float) -> None:
        self.set_height_core(value, False)

    def set_percent_height(self, value: float) -> None:
        # When angle is between 45 and 135 degrees or between 225 and 315 degrees, MS Word switches relative dimensions.
        if self.switch_percent_dimensions:
            self.set_width_safe(value)
        else:
            self.set_height_safe(value)

    def set_percent_width(self, value: float) -> None:
        # When angle is between 45 and 135 degrees or between 225 and 315 degrees, MS Word switches relative dimensions.
        if self.switch_percent_dimensions:
            self.set_height_safe(value)
        else:
            self.set_width_safe(value)

    @overload
    def set_size_safe(self, width: float, height: float, /) -> None: ...

    @overload
    def set_size_safe(self, width: float, height: float, imageSize: SizeD, rotationAng: float, /) -> None: ...

    def set_size_safe(self, width: float, height: float, imageSize: SizeD = ..., rotationAng: float = ..., /) -> None:
        from aspose.words_foss.model.drawing import shapesizevalidationhelper

        if imageSize is ...:
            imageSize = None
        if rotationAng is ...:
            rotationAng = 0.0

        scaledImageSize = shapesizevalidationhelper.get_scaled_image_size(self, width, height, imageSize, rotationAng)

        self.set_width_safe(scaledImageSize.width)
        self.set_height_safe(scaledImageSize.height)

    def set_width_safe(self, value: float) -> None:
        self.set_width_core(value, False)

    @property
    def switch_percent_dimensions(self) -> bool:
        rotation = mathutil.normalize_angle(self.rotation)
        return (rotation >= 45 and rotation < 135) or (rotation >= 225 and rotation < 315)

    def update_height_from_percent(self, ps: PageSetup) -> None:
        objHeightPercent = self.height_percent
        if objHeightPercent is None:
            return

        percent = int(objHeightPercent) / 1000.0

        # Height cannot be negative or zero.
        if percent <= 0:
            return

        newHeight = self.height
        relativeVerticalSize = self.relative_vertical_size
        if relativeVerticalSize == relativeverticalsize.RelativeVerticalSize.Margin:
            newHeight = ps.content_height * percent
        elif relativeVerticalSize == relativeverticalsize.RelativeVerticalSize.Page:
            newHeight = ps.page_height * percent
        elif relativeVerticalSize in (
            relativeverticalsize.RelativeVerticalSize.TopMargin,
            relativeverticalsize.RelativeVerticalSize.OuterMargin,  # For some reason MS Word calculates outside and inside margins as the top margin.
            relativeverticalsize.RelativeVerticalSize.InnerMargin,
        ):
            newHeight = ps.top_margin * percent
        elif relativeVerticalSize == relativeverticalsize.RelativeVerticalSize.BottomMargin:
            newHeight = ps.bottom_margin * percent
        else:
            # All others are not valid.
            pass

        self._ShapeBase__bounds_for_relative_size = SizeF(self._ShapeBase__bounds_for_relative_size.width, newHeight)

        if self.markup_language == shapemarkuplanguage.ShapeMarkupLanguage.Dml:
            from aspose.words_foss.model.drawing import shapesizevalidationhelper

            # Get left and right effect extent.
            effectExtentTop = convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentTop)))
            effectExtentBottom = convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentBottom)))

            # ItEffects extends are absolute and their values does not depend on relative width.
            if not mathutil.is_zero(effectExtentTop) or not mathutil.is_zero(effectExtentBottom):
                # In case of 3D effects size might be negative, it seems min size is acceptable here.
                newHeight = max(shapesizevalidationhelper.MinShapeSize, newHeight - effectExtentTop - effectExtentBottom)

        self.set_percent_height(abs(newHeight))

    def update_width_from_percent(self, ps: PageSetup) -> None:
        # andrnosk: WORDSNET-9684 Mimic MS Word behavior and do not update
        # shape width in case when TextBox shape is Square and text layout is vertical.
        # WORDSNET-13632 MSW for another shapes with vertical text layout and in-line shapes
        # does not update shape width.
        if self.is_percent_width_inapplicable:
            return

        objWidthPercent = self.width_percent
        if objWidthPercent is None:
            return

        percent = int(objWidthPercent) / 1000.0
        # Width cannot be negative or zero.
        if percent <= 0:
            return

        newWidth = self.width
        relativeHorizontalSize = self.relative_horizontal_size
        if relativeHorizontalSize == relativehorizontalsize.RelativeHorizontalSize.Margin:
            newWidth = ps.content_width * percent
        elif relativeHorizontalSize == relativehorizontalsize.RelativeHorizontalSize.Page:
            newWidth = ps.page_width * percent
        elif relativeHorizontalSize in (
            relativehorizontalsize.RelativeHorizontalSize.LeftMargin,
            relativehorizontalsize.RelativeHorizontalSize.OuterMargin,  # In this simplistic algorithm outside margin is a left margin.
        ):
            newWidth = ps.left_margin * percent
        elif relativeHorizontalSize in (
            relativehorizontalsize.RelativeHorizontalSize.RightMargin,
            relativehorizontalsize.RelativeHorizontalSize.InnerMargin,  # In this simplistic algorithm inside margin is a right margin.
        ):
            newWidth = ps.right_margin * percent
        else:
            # All others are not valid.
            pass

        self._ShapeBase__bounds_for_relative_size = SizeF(newWidth, self._ShapeBase__bounds_for_relative_size.height)

        if self.markup_language == shapemarkuplanguage.ShapeMarkupLanguage.Dml:
            from aspose.words_foss.model.drawing import shapesizevalidationhelper

            # Get left and right effect extent.
            effectExtentLeft = convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentLeft)))
            effectExtentRight = convertutilcore.emu_to_point(int(self.fetch_shape_attr_internal(shapeattr.DmlEffectExtentRight)))

            # Effects extends are absolute and their values does not depend on relative width.
            if not mathutil.is_zero(effectExtentLeft) or not mathutil.is_zero(effectExtentRight):
                # In case of 3D effects size might be negative, it seems min size is acceptable here.
                newWidth = max(shapesizevalidationhelper.MinShapeSize, newWidth - effectExtentLeft - effectExtentRight)

        self.set_percent_width(abs(newWidth))

    def validate_zero_size_shape(self) -> None:
        # andrnosk: WORDSNET-775 If shape size equals zero but shape has image,
        # we have to set shape size equals image size.

        if not mathutil.is_zero(self.width) or not mathutil.is_zero(self.height):
            return

        imageSize = self.get_shape_image_size()
        if imageSize is not None:
            self.set_width_safe(imageSize.width_points)
            self.set_height_safe(imageSize.height_points)