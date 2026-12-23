from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss.model.drawing.core.dml.dmlextensionlistsource import DmlExtensionListSource
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlbevel import DmlBevel
    from aspose.words_foss.model.drawing.core.dml.colors.dmlcolor import DmlColor
    from aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetmaterialtype import DmlPresetMaterialType
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    DmlPresetMaterialType = _lazy_import(globals(), 'DmlPresetMaterialType', 'aspose.words_foss.model.drawing.core.dml.scene3d.dmlpresetmaterialtype', 'DmlPresetMaterialType')


def _object_equals(a: object, b: object) -> bool:
    if a is b:
        return True
    if a is None or b is None:
        return False
    return a == b


class DmlShape3DProperties(DmlExtensionListSource):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, isTheme: bool, /) -> None: ...
    def __init__(self, isTheme: bool = ..., /) -> None:
        super().__init__()
        if isTheme is ...:
            isTheme = False
        self.__bevel_top: DmlBevel = None
        self.__bevel_bottom: DmlBevel = None
        self.__contour_color: DmlColor = None
        self.__extrusion_color: DmlColor = None
        self.__z: float = 0.0
        self.__contour_width: float = 0.0
        self.__extrusion_height: float = 0.0
        self.__preset_material: DmlPresetMaterialType = DmlPresetMaterialType.WarmMatte
        self.__is_theme: bool = isTheme

    @property
    def bevel_bottom(self) -> DmlBevel:
        return self.__bevel_bottom

    @bevel_bottom.setter
    def bevel_bottom(self, value: DmlBevel) -> None:
        self.__bevel_bottom = value

    @property
    def bevel_top(self) -> DmlBevel:
        return self.__bevel_top

    @bevel_top.setter
    def bevel_top(self, value: DmlBevel) -> None:
        self.__bevel_top = value

    def clone(self) -> DmlShape3DProperties:
        lhs: DmlShape3DProperties = copy.copy(self)
        if self.__bevel_top is not None:
            lhs.__bevel_top = self.__bevel_top.clone()

        if self.__bevel_bottom is not None:
            lhs.__bevel_bottom = self.__bevel_bottom.clone()

        if self.__contour_color is not None:
            lhs.__contour_color = self.__contour_color.clone()

        if self.__extrusion_color is not None:
            lhs.__extrusion_color = self.__extrusion_color.clone()

        lhs.__z = self.__z
        lhs.contour_width = self.contour_width
        lhs.extrusion_height = self.extrusion_height
        lhs.preset_material = self.preset_material

        lhs.extensions = self.clone_extensions()

        return lhs

    @property
    def contour_color(self) -> DmlColor:
        return self.__contour_color

    @contour_color.setter
    def contour_color(self, value: DmlColor) -> None:
        self.__contour_color = value

    @property
    def contour_width(self) -> float:
        return self.__contour_width

    @contour_width.setter
    def contour_width(self, value: float) -> None:
        self.__contour_width = value

    def equals(self, obj: object) -> bool:
        # Same instance.
        if obj is self:
            return True

        # Type or hashcode does not match.
        if not argumentutil.type_and_hash_code_matches(self, obj):
            return False

        value: DmlShape3DProperties = obj

        return (
            value.preset_material == self.preset_material
            and mathutil.are_equal(value.z, self.z)
            and mathutil.are_equal(value.contour_width, self.contour_width)
            and mathutil.are_equal(value.extrusion_height, self.extrusion_height)
            and _object_equals(value.bevel_top, self.bevel_top)
            and _object_equals(value.bevel_bottom, self.bevel_bottom)
            and _object_equals(value.contour_color, self.contour_color)
            and _object_equals(value.extrusion_color, self.extrusion_color)
        )

    @property
    def extrusion_color(self) -> DmlColor:
        return self.__extrusion_color

    @extrusion_color.setter
    def extrusion_color(self, value: DmlColor) -> None:
        self.__extrusion_color = value

    @property
    def extrusion_height(self) -> float:
        return self.__extrusion_height

    @extrusion_height.setter
    def extrusion_height(self, value: float) -> None:
        self.__extrusion_height = value

    def get_hash_code(self) -> int:
        hash_code = 0
        if self.bevel_top is not None:
            hash_code ^= self.bevel_top.get_hash_code()
        if self.bevel_bottom is not None:
            hash_code ^= self.bevel_bottom.get_hash_code()
        if self.contour_color is not None:
            hash_code ^= self.contour_color.get_hash_code()
        if self.extrusion_color is not None:
            hash_code ^= self.extrusion_color.get_hash_code()
        hash_code ^= hash(self.z)
        hash_code ^= hash(self.contour_width)
        hash_code ^= hash(self.extrusion_height)
        hash_code ^= hash(self.preset_material)

        return hash_code

    @property
    def is_theme(self) -> bool:
        return self.__is_theme

    @property
    def preset_material(self) -> DmlPresetMaterialType:
        return self.__preset_material

    @preset_material.setter
    def preset_material(self, value: DmlPresetMaterialType) -> None:
        self.__preset_material = value

    @property
    def z(self) -> float:
        return self.__z

    @z.setter
    def z(self, value: float) -> None:
        self.__z = value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()