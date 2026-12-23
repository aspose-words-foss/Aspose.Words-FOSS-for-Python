from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class OpcRelationship:
    """An OPC package relationship: its id, type, target and whether the target is external."""

    def __init__(self, id: str, type: str, target: str, isExternal: bool) -> None:
        # Check that arguments are not empty.
        argumentutil.check_has_chars(id, "id")
        argumentutil.check_has_chars(type, "type")
        argumentutil.check_has_chars(target, "target")

        self.__id: str = id
        self.__target: str = target
        self.__type: str = type
        self.__is_external: bool = isExternal

    def clone(self) -> OpcRelationship:
        return copy.copy(self)

    @property
    def id(self) -> str:
        return self.__id

    @property
    def is_external(self) -> bool:
        return self.__is_external

    @property
    def target(self) -> str:
        return self.__target

    @property
    def type_(self) -> str:
        return self.__type