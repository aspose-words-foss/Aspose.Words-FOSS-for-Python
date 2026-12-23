from __future__ import annotations

import copy

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
    from aspose.foundation.base import arrayutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')


class CustomPart:
    def __init__(self) -> None:
        self.__original_id: str = None
        self.__name: str = ""
        self.__relationship_type: str = ""
        self.__is_external: bool = False
        self.__content_type: str = ""
        self.__data: list[int] = arrayutil.EmptyByteArray
        self.__parent_part_name: str = None

    def clone(self) -> CustomPart:
        # Shallow copy is enough here.
        return copy.copy(self)

    @property
    def content_type(self) -> str:
        return self.__content_type

    @content_type.setter
    def content_type(self, value: str) -> None:
        argumentutil.check_not_null(value, "contentType")
        self.__content_type = value

    @property
    def data(self) -> list[int]:
        return self.__data

    @data.setter
    def data(self, value: list[int]) -> None:
        if isinstance(value, (bytes, bytearray, memoryview)):
            value = list(value)
        argumentutil.check_not_null(value, "data")
        self.__data = value

    @property
    def is_external(self) -> bool:
        return self.__is_external

    @is_external.setter
    def is_external(self, value: bool) -> None:
        self.__is_external = value

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        argumentutil.check_not_null(value, "name")
        self.__name = value

    @property
    def original_id(self) -> str:
        return self.__original_id

    @original_id.setter
    def original_id(self, value: str) -> None:
        self.__original_id = value

    @property
    def parent_part_name(self) -> str:
        return self.__parent_part_name

    @parent_part_name.setter
    def parent_part_name(self, value: str) -> None:
        self.__parent_part_name = value

    @property
    def relationship_type(self) -> str:
        return self.__relationship_type

    @relationship_type.setter
    def relationship_type(self, value: str) -> None:
        argumentutil.check_not_null(value, "relationshipType")
        self.__relationship_type = value

    data = _api.as_bytes(data)
