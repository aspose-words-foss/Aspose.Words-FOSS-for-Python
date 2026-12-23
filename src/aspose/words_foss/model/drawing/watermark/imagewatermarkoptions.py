from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class ImageWatermarkOptions:
    __auto_scale: float = 0.0
    __max_value: float = 65.5

    def __init__(self) -> None:
        self.__scale: float = self.__auto_scale
        self.__is_washout: bool = True

    @property
    def is_scale_auto(self) -> bool:
        return self.__scale == self.__auto_scale

    @property
    def is_washout(self) -> bool:
        return self.__is_washout

    @is_washout.setter
    def is_washout(self, value: bool) -> None:
        self.__is_washout = value

    @property
    def scale(self) -> float:
        return self.__scale

    @scale.setter
    def scale(self, value: float) -> None:
        self.set_scale_internal(value)

    def set_scale_internal(self, value: float) -> None:
        self.__scale = argumentutil.validate_range(value, 0.0, 0.0, self.__max_value, self.__max_value, True, "Scale")