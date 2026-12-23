from __future__ import annotations

import copy

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class CustomXmlProperty:
    def __init__(self, name: str, uri: str, value: str) -> None:
        argumentutil.check_not_null(name, "name")
        self.__name = name

        self.uri = uri
        self.value = value

    def clone(self) -> CustomXmlProperty:
        # Shallow copy is actually enough because all fields are strings.
        return copy.copy(self)

    @property
    def name(self) -> str:
        return self.__name

    @property
    def uri(self) -> str:
        return self.__uri

    @uri.setter
    def uri(self, value: str) -> None:
        argumentutil.check_not_null(value, "uri")
        self.__uri = value

    @property
    def value(self) -> str:
        return self.__value

    @value.setter
    def value(self, value: str) -> None:
        argumentutil.check_not_null(value, "value")
        self.__value = value