from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor
from aspose.words_foss.model.drawing.core.dml.colors.dmlschemecolor import DmlSchemeColor
from aspose.words_foss.model.formatting.icomplexattr import IComplexAttr
from aspose.words_foss.model.drawing.core.dml.fills.idmlcolorable import IDmlColorable
from aspose.words_foss.model.drawing.core.ifill import IFill
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.drawing.drcolor import DrColor
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype import DmlFillType
    from aspose.words_foss.model.drawing.core.filltypecore import FillTypeCore
    from aspose.words_foss.model.drawing.core.gradientcolor import GradientColor
    from aspose.words_foss.model.drawing.gradientstyle import GradientStyle
    from aspose.words_foss.model.drawing.gradientvariant import GradientVariant
    from aspose.words_foss.model.drawing.core.ifillable import IFillable
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    DmlFillType = _lazy_import(globals(), 'DmlFillType', 'aspose.words_foss.model.drawing.core.dml.fills.dmlfilltype', 'DmlFillType')
    FillTypeCore = _lazy_import(globals(), 'FillTypeCore', 'aspose.words_foss.model.drawing.core.filltypecore', 'FillTypeCore')
    GradientStyle = _lazy_import(globals(), 'GradientStyle', 'aspose.words_foss.model.drawing.gradientstyle', 'GradientStyle')
    GradientVariant = _lazy_import(globals(), 'GradientVariant', 'aspose.words_foss.model.drawing.gradientvariant', 'GradientVariant')


class DmlFill(IDmlColorable, IFill, IComplexAttr):
    MsgInvalidAction: str = "Object doesn't support this action."
    MsgValueOutOfRange: str = "The specified value is out of range."

    def __init__(self) -> None:
        self.__parent: IFillable = None
        self.__theme_provider: IThemeProvider = None

    @property
    def angle(self) -> float:
        return 0.0

    @angle.setter
    def angle(self, value: float) -> None:
        # Ignore.
        pass

    def apply_style_color(self, styleColor: DmlColor) -> None:
        # By default does nothing.
        pass

    def clone(self) -> DmlFill:
        raise NotImplementedError

    @property
    def color_2_internal(self) -> DrColor:
        color = self.dml_color_2_internal
        if color is not None:
            return color.create_dr_color(self.theme_provider, None)
        return DrColor.Empty

    @color_2_internal.setter
    def color_2_internal(self, value: DrColor) -> None:
        self.dml_color_2_internal = DmlHexRgbColor.from_dr_color(value)

    @property
    def color_internal(self) -> DrColor:
        color = self.dml_color_internal
        if color is not None:
            return color.create_dr_color(self.theme_provider, None)
        return DrColor.Empty

    @color_internal.setter
    def color_internal(self, value: DrColor) -> None:
        self.dml_color_internal = DmlHexRgbColor.from_dr_color(value)

    @property
    def color_internal_unmodified(self) -> DrColor:
        color = self.dml_color_internal
        if color is not None:
            return color.create_unmodified_dr_color(self.theme_provider)
        return DrColor.Empty

    @staticmethod
    def create(type: DmlFillType) -> DmlFill:
        from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
        from aspose.words_foss.model.drawing.core.dml.fills.dmlgradientfill import DmlGradientFill
        from aspose.words_foss.model.drawing.core.dml.fills.dmlgroupfill import DmlGroupFill
        from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
        from aspose.words_foss.model.drawing.core.dml.fills.dmlpatternfill import DmlPatternFill
        from aspose.words_foss.model.drawing.core.dml.fills.dmlsolidfill import DmlSolidFill
        from aspose.words_foss.model.drawing.core.dml.fills.dmlstylefill import DmlStyleFill

        if type == DmlFillType.BlipFill:
            return DmlBlipFill()
        if type == DmlFillType.GradientFill:
            return DmlGradientFill()
        if type == DmlFillType.GroupFill:
            return DmlGroupFill()
        if type == DmlFillType.NoFill:
            return DmlNoFill()
        if type == DmlFillType.PatternFill:
            return DmlPatternFill()
        if type == DmlFillType.SolidFill:
            return DmlSolidFill()
        if type == DmlFillType.StyleFill:
            return DmlStyleFill()
        raise ArgumentOutOfRangeException("type", type, None)

    def deep_clone_complex_attr(self) -> IComplexAttr:
        return self.clone()

    @property
    def dml_color_2_internal(self) -> DmlColor:
        return None

    @dml_color_2_internal.setter
    def dml_color_2_internal(self, value: DmlColor) -> None:
        pass

    @property
    def dml_color_internal(self) -> DmlColor:
        return None

    @dml_color_internal.setter
    def dml_color_internal(self, value: DmlColor) -> None:
        pass

    @property
    def dml_fill_type(self) -> DmlFillType:
        raise NotImplementedError

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlFill = obj
        return value.dml_fill_type == self.dml_fill_type

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    @property
    def fill_type(self) -> FillTypeCore:
        return FillTypeCore.Solid

    @fill_type.setter
    def fill_type(self, value: FillTypeCore) -> None:
        # Do nothing for DML shape fill.
        pass

    @property
    def focus(self) -> int:
        # Return zero for Dml shape fill. Cannot find suitable attribute for Dml fill.
        return 0

    @focus.setter
    def focus(self, value: int) -> None:
        # Do nothing for Dml shape fill.
        pass

    @property
    def focus_left(self) -> float:
        # Return zero for Dml shape fill. Cannot find suitable attribute for Dml fill.
        return 0.0

    @focus_left.setter
    def focus_left(self, value: float) -> None:
        # Do nothing for Dml shape fill.
        pass

    @property
    def focus_top(self) -> float:
        # Return zero for Dml shape fill. Cannot find suitable attribute for Dml fill.
        return 0.0

    @focus_top.setter
    def focus_top(self, value: float) -> None:
        # Do nothing for Dml shape fill.
        pass

    def get_hash_code(self) -> int:
        hash_code = hash(self.dml_fill_type)
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @property
    def gradient_colors(self) -> list[GradientColor]:
        return None

    @property
    def gradient_style(self) -> GradientStyle:
        return GradientStyle.None_

    @property
    def gradient_variant(self) -> GradientVariant:
        return GradientVariant.None_

    @property
    def image_bytes(self) -> list[int]:
        return None

    @property
    def is_inherited_complex_attr(self) -> bool:
        return False

    @property
    def lock_aspect_ratio(self) -> bool:
        # Return false for Dml shape fill. Cannot find this attribute for Dml blip fill.
        return False

    @lock_aspect_ratio.setter
    def lock_aspect_ratio(self, value: bool) -> None:
        # Do nothing for Dml shape fill.
        pass

    @property
    def on(self) -> bool:
        return True

    @on.setter
    def on(self, value: bool) -> None:
        # Check if nothing to do.
        if value:
            return

        # IN. Actually, Word also saves an existing fill to the 'a14:hiddenFill' extension.
        from aspose.words_foss.model.drawing.core.dml.fills.dmlnofill import DmlNoFill
        self.parent.set_fill(DmlNoFill())

    @property
    def opacity(self) -> float:
        color = self.dml_color_internal
        if color is not None:
            alpha = color.alpha
            if alpha is not None:
                return alpha.value
        return 1.0

    @opacity.setter
    def opacity(self, value: float) -> None:
        color = self.dml_color_internal
        if color is not None:
            color.update_alpha(value)

    @property
    def opacity_2(self) -> float:
        color = self.dml_color_2_internal
        if color is not None:
            alpha = color.alpha
            if alpha is not None:
                return alpha.value
        return 1.0

    @opacity_2.setter
    def opacity_2(self, value: float) -> None:
        color = self.dml_color_2_internal
        if color is not None:
            color.update_alpha(value)

    @property
    def parent(self) -> IFillable:
        return self.__parent

    @parent.setter
    def parent(self, value: IFillable) -> None:
        self.__parent = value

    def resolve_theme_colors(self, themeProvider: IThemeProvider) -> None:
        # Resolve ForeColor.
        scheme_color = self.dml_color_internal
        if isinstance(scheme_color, DmlSchemeColor):
            self.dml_color_internal = scheme_color.resolve(themeProvider)

        # Resolve BackColor.
        scheme_color = self.dml_color_2_internal
        if isinstance(scheme_color, DmlSchemeColor):
            self.dml_color_2_internal = scheme_color.resolve(themeProvider)

    @property
    def rotate_with_shape(self) -> bool:
        return False

    @rotate_with_shape.setter
    def rotate_with_shape(self, value: bool) -> None:
        raise InvalidOperationException(DmlFill.MsgValueOutOfRange)

    def set_image_bytes(self, imageBytes: list[int]) -> None:
        if isinstance(imageBytes, (bytes, bytearray, memoryview)):
            imageBytes = list(imageBytes)
        if self.dml_fill_type == DmlFillType.BlipFill:
            from aspose.words_foss.model.drawing.core.dml.fills.dmlblipfill import DmlBlipFill
            blip_fill: DmlBlipFill = self
            blip_fill.blip.embed_image = imageBytes

    @property
    def theme_provider(self) -> IThemeProvider:
        if self.__theme_provider is None:
            if self.__parent is not None:
                return self.__parent.fillable_theme_provider
            return None
        return self.__theme_provider

    @theme_provider.setter
    def theme_provider(self, value: IThemeProvider) -> None:
        self.__theme_provider = value