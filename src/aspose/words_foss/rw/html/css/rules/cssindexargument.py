from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.foundation.common import formatterpal
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')


class CssIndexArgument:
    def __init__(self, step: int, offset: int) -> None:
        self.__step: int = step
        self.__offset: int = offset

    def get_text(self) -> str:
        result = StringBuilder()

        if self.__step == -1:
            result.append("-n")
        elif self.__step == 0:
            pass
        elif self.__step == 1:
            result.append('n')
        else:
            result.append(formatterpal.int_to_str(self.__step)).append('n')

        if (self.__offset != 0) or (self.__step == 0):
            if (self.__offset > 0) and (self.__step != 0):
                result.append('+')
            result.append(formatterpal.int_to_str(self.__offset))

        return result.to_string()

    def matches(self, index: int) -> bool:

        shifted_index = index + 1 - self.__offset
        if self.__step > 0:
            return (shifted_index >= 0) and (shifted_index % self.__step == 0)
        elif self.__step < 0:
            return (shifted_index <= 0) and (shifted_index % self.__step == 0)
        else:
            return shifted_index == 0