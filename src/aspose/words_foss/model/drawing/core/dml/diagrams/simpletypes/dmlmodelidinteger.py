from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class DmlModelIdInteger(DmlModelId):
    def __init__(self, value: int) -> None:
        self.__value: int = value

    @overload
    def equals(self, other: DmlModelIdInteger, /) -> bool: ...
    @overload
    def equals(self, obj: object, /) -> bool: ...
    def equals(self, other: DmlModelIdInteger | object, /) -> bool:
        if other is None:
            return False
        if self is other:
            return True
        if type(other) is not DmlModelIdInteger:
            return False
        return self.__value == other.__value

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __str__(self) -> str:
        return self.to_string()

    def get_hash_code(self) -> int:
        return self.__value

    def to_string(self) -> str:
        return formatterpal.int_to_str(self.__value)

    @property
    def value(self) -> int:
        return self.__value