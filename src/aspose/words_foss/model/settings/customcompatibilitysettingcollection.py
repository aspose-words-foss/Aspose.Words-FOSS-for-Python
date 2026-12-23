from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.words_foss.model.settings.customcompatibilitysetting import CustomCompatibilitySetting
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')

# C# raises ArgumentOutOfRangeException here. dotnet.exceptions is not named in
# externals, so IndexError stands in for it.
_INDEX_OUT_OF_RANGE = (
    "Index was out of range. Must be non-negative and less than the size of the "
    "collection. (Parameter 'index')"
)


class CustomCompatibilitySettingCollection:
    def __init__(self) -> None:
        self.__items: list[CustomCompatibilitySetting] = []

    def add(self, value: CustomCompatibilitySetting) -> int:
        argumentutil.check_not_null(value, "value")
        self.__items.append(value)
        return len(self.__items) - 1

    def clear(self) -> None:
        self.__items.clear()

    def clone(self) -> CustomCompatibilitySettingCollection:
        lhs = CustomCompatibilitySettingCollection()
        for item in self.__items:
            lhs.__items.append(item.clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[CustomCompatibilitySetting]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[CustomCompatibilitySetting]:
        return iter(self.get_enumerator())

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__items):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        del self.__items[index]

    def __getitem__(self, index: int | str) -> CustomCompatibilitySetting:
        if isinstance(index, str):
            for item in self.__items:
                if item.name == index:
                    return item
            return None
        if not 0 <= index < len(self.__items):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        return self.__items[index]

    def __setitem__(self, index: int, value: CustomCompatibilitySetting) -> None:
        argumentutil.check_not_null(value, "value")
        if not 0 <= index < len(self.__items):
            raise IndexError(_INDEX_OUT_OF_RANGE)
        self.__items[index] = value