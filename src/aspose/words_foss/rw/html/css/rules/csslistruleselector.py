from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')


class CssListRuleSelector:
    def __init__(self, listDefName: str, listLevelName: str, lfoName: str) -> None:
        self.__list_def_name = listDefName
        self.__list_level_name = listLevelName.lower()
        self.__lfo_name = lfoName

    def equals(self, obj: object) -> bool:
        if obj is None:
            return False
        if self is obj:
            return True
        if type(self) is not type(obj):
            return False

        other = obj
        return (
            (self.__list_def_name == other.__list_def_name)
            and (self.__list_level_name == other.__list_level_name)
            and (self.__lfo_name == other.__lfo_name)
        )

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        hash_code = 818794172
        for part in (self.__list_def_name, self.__list_level_name, self.__lfo_name):
            part_hash = 0 if part is None else hash(part)
            hash_code = (hash_code * -1521134295 + part_hash) & 0xFFFFFFFF
        if hash_code >= 0x80000000:
            hash_code -= 0x100000000
        return hash_code

    def __hash__(self) -> int:
        return self.get_hash_code()

    @overload
    def get_lfo_selector(self) -> CssListRuleSelector: ...
    @overload
    def get_lfo_selector(self, listLevelName: str, /) -> CssListRuleSelector: ...
    def get_lfo_selector(self, listLevelName: str = ..., /) -> CssListRuleSelector:
        if listLevelName is ...:
            listLevelName = ""
        return CssListRuleSelector(self.__list_def_name, listLevelName, self.__lfo_name)

    @overload
    def get_list_def_selector(self) -> CssListRuleSelector: ...
    @overload
    def get_list_def_selector(self, listLevelName: str, /) -> CssListRuleSelector: ...
    def get_list_def_selector(self, listLevelName: str = ..., /) -> CssListRuleSelector:
        if listLevelName is ...:
            listLevelName = ""
        return CssListRuleSelector(self.__list_def_name, listLevelName, "")

    @property
    def is_lfo_selector(self) -> bool:
        return stringutil.has_chars(self.__list_def_name) and stringutil.has_chars(self.__lfo_name)

    @property
    def is_list_def_selector(self) -> bool:
        return stringutil.has_chars(self.__list_def_name) and not stringutil.has_chars(self.__lfo_name)

    @property
    def lfo_name(self) -> str:
        return self.__lfo_name

    @property
    def list_def_name(self) -> str:
        return self.__list_def_name

    @property
    def list_level_name(self) -> str:
        return self.__list_level_name