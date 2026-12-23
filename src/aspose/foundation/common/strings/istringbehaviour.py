from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.common.strings.istring import IString
    from aspose.foundation.common.strings.istringbuilder import IStringBuilder


class IStringBehaviour(ABC):
    @overload
    def create_builder(self) -> IStringBuilder: ...
    @overload
    def create_builder(self, value: IString, /) -> IStringBuilder: ...
    @overload
    def create_builder(self, capacity: int, /) -> IStringBuilder: ...
    @abstractmethod
    def create_builder(self, value: IString | int = ..., /) -> IStringBuilder:
        raise NotImplementedError

    @abstractmethod
    def create_string(self, value: str) -> IString:
        raise NotImplementedError

    @property
    @abstractmethod
    def empty_string(self) -> IString:
        raise NotImplementedError

    @abstractmethod
    def is_null_or_empty(self, value: IString) -> bool:
        raise NotImplementedError