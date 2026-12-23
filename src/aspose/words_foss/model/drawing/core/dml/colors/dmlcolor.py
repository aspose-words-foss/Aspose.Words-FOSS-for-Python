from __future__ import annotations

from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlalpha import DmlAlpha
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import listutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.common import formatterpal
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype import DmlColorModifierType
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolortype import DmlColorType
    from aspose.words_foss.model.drawing.core.dml.colors.modifiers.idmlcolormodifier import IDmlColorModifier
    from aspose.words_foss.model.drawing.core.dml.themes.ithemeprovider import IThemeProvider
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    listutil = _lazy_import(globals(), 'listutil', 'aspose.foundation.base', 'listutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DrColor = _lazy_import(globals(), 'DrColor', 'aspose.foundation.drawing.drcolor', 'DrColor')
    DmlColorModifierType = _lazy_import(globals(), 'DmlColorModifierType', 'aspose.words_foss.model.drawing.core.dml.colors.modifiers.dmlcolormodifiertype', 'DmlColorModifierType')


class DmlColor:
    __static_init_done: bool = False
    __lazy_empty: DmlColor = None

    def __init__(self) -> None:
        self.__color_modifiers: list[IDmlColorModifier] = None

    @staticmethod
    def add_alpha_modifier(color: DmlColor, value: float) -> None:
        alpha = DmlAlpha()
        alpha.value = value
        color.color_modifiers.append(alpha)

    @property
    def alpha(self) -> DmlAlpha:
        index = self.index_of(DmlColorModifierType.Alpha)
        if index == -1:
            return None
        return self.color_modifiers[index]

    @alpha.setter
    def alpha(self, value: DmlAlpha) -> None:
        index = self.index_of(DmlColorModifierType.Alpha)
        if index != -1:
            if value is not None:
                self.color_modifiers[index] = value
            else:
                del self.color_modifiers[index]
        else:
            if value is not None:
                self.color_modifiers.append(value)

    def apply_color_modifiers_to(self, color: DrColor, additionalModifier: IDmlColorModifier) -> DrColor:
        for color_modificator in self.color_modifiers:
            color = color_modificator.modify(color)

        if additionalModifier is not None:
            color = additionalModifier.modify(color)

        return color

    def apply_style_color(self, styleColor: DmlColor) -> None:
        pass

    def clone(self) -> DmlColor:
        raise NotImplementedError

    @property
    def color_modifiers(self) -> list[IDmlColorModifier]:
        if self.__color_modifiers is None:
            self.__color_modifiers = []
        return self.__color_modifiers

    @color_modifiers.setter
    def color_modifiers(self, value: list[IDmlColorModifier]) -> None:
        self.__color_modifiers = value

    @property
    def color_type(self) -> DmlColorType:
        raise NotImplementedError

    def copy_color_modifiers_to(self, color: DmlColor) -> None:
        new_modifiers: list[IDmlColorModifier] = []
        for color_modifier in self.color_modifiers:
            new_modifiers.append(color_modifier.clone())
        color.color_modifiers = new_modifiers

    def create_dr_color(self, themeProvider: IThemeProvider, additionalModifier: IDmlColorModifier) -> DrColor:
        color = self.create_unmodified_dr_color(themeProvider)
        color = self.apply_color_modifiers_to(color, additionalModifier)
        return color

    @staticmethod
    def create_from_argb(alpha: float, r: int, g: int, b: int) -> DmlColor:
        from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor

        color = DmlHexRgbColor()

        # Exclude drColor.A, it will be added as color modifier.
        dr_color_without_a = DrColor(0, r, g, b)
        color.value = formatterpal.int_to_str_x_6(dr_color_without_a.to_argb())

        # Add modifier for alpha.
        if not mathutil.are_equal(alpha, 1):
            DmlColor.add_alpha_modifier(color, alpha)

        return color

    @staticmethod
    def create_from_dr_color(drColor: DrColor) -> DmlColor:
        return DmlColor.create_from_argb(drColor.a / 255, drColor.r, drColor.g, drColor.b)

    def create_unmodified_color(self, themeProvider: IThemeProvider) -> DrColor:
        raise NotImplementedError

    def create_unmodified_dr_color(self, themeProvider: IThemeProvider) -> DrColor:
        return self.create_unmodified_color(themeProvider)

    @staticmethod
    def empty() -> DmlColor:
        DmlColor.ensure_static_init()
        return DmlColor.__lazy_empty

    @staticmethod
    def ensure_static_init() -> None:
        if DmlColor.__static_init_done:
            return
        DmlColor.__static_init_done = True
        from aspose.words_foss.model.drawing.core.dml.colors.dmlhexrgbcolor import DmlHexRgbColor

        DmlColor.__lazy_empty = DmlHexRgbColor.from_dr_color(DrColor.Empty)

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value = obj

        return (self.color_type == value.color_type) and listutil.check_are_equals(value.color_modifiers, self.color_modifiers)

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def get_color_modifier(self, type: DmlColorModifierType) -> IDmlColorModifier:
        index = self.index_of(type)
        return self.color_modifiers[index] if index >= 0 else None

    def get_hash_code(self) -> int:
        hash_value = int(self.color_type)
        hash_value ^= self.get_modifiers_hash_code()
        return hash_value

    def get_modifiers_hash_code(self) -> int:
        hash_value = 0
        for modifier in self.color_modifiers:
            hash_value ^= hash(modifier)
        return hash_value

    def index_of(self, type: DmlColorModifierType) -> int:
        modifiers = self.color_modifiers
        for i in range(len(modifiers)):
            if modifiers[i].modifier_type == type:
                return i
        return -1

    @property
    def is_empty(self) -> bool:
        return False

    def update_alpha(self, value: float) -> DmlColor:
        alpha = self.alpha
        if alpha is None:
            alpha = DmlAlpha()
            self.color_modifiers.append(alpha)
        alpha.value = value
        return self