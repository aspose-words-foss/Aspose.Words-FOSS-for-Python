from __future__ import annotations

import uuid
from typing import overload

from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId


class DmlModelIdGuid(DmlModelId):
    def __init__(self, value: str) -> None:
        super().__init__()
        self.__value: str = str(uuid.UUID(str(value)))

    @overload
    def equals(self, other: DmlModelIdGuid, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: DmlModelIdGuid | object, /) -> bool:
        if other is None:
            return False
        if self is other:
            return True
        if type(other) is not DmlModelIdGuid:
            return False
        return self.__value == other.__value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def get_hash_code(self) -> int:
        return hash(self.__value)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def to_string(self) -> str:
        return self.__value

    def __str__(self) -> str:
        return self.to_string()

    @property
    def value(self) -> str:
        return self.__value