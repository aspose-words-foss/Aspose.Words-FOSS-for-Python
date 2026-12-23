from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import argumentutil
else:
    argumentutil = _lazy_import(globals(), 'argumentutil', 'aspose.foundation.base', 'argumentutil')


class SdtListItem:
    @overload
    def __init__(self, displayText: str, value: str, /) -> None: ...
    @overload
    def __init__(self, value: str, /) -> None: ...
    @overload
    def __init__(self) -> None: ...
    def __init__(self, displayText: str = ..., value: str = ..., /) -> None:
        if value is ...:
            if displayText is ...:
                self.__value = None
                self.__display_text = None
                return
            value = displayText
        self.__display_text = displayText
        argumentutil.check_has_chars(value, "value")
        self.__value = value

    def clone(self) -> SdtListItem:
        return copy.copy(self)

    @property
    def display_text(self) -> str:
        return self.__display_text

    @display_text.setter
    def display_text(self, value: str) -> None:
        self.__display_text = value

    @property
    def value(self) -> str:
        return self.__value


from inspect import getattr_static as _static

SdtListItem.__init__ = _api.keywords(_static(SdtListItem, '__init__'), False, [['displayText', 'value'], ['value'], []])
