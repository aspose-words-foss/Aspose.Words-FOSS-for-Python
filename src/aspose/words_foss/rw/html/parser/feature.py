from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.numericversionvector import NumericVersionVector
else:
    NumericVersionVector = _lazy_import(globals(), 'NumericVersionVector', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.numericversionvector', 'NumericVersionVector')


class Feature:
    @overload
    def __init__(self, name: str, /) -> None: ...
    @overload
    def __init__(self, name: str, majorVersion: int, minorVersion: int, /) -> None: ...
    def __init__(self, name: str, majorVersion: int = ..., minorVersion: int = ..., /) -> None:
        self.__name: str = name.lower()
        self.__version: NumericVersionVector = None
        if majorVersion is not ...:
            self.__version = NumericVersionVector(majorVersion, minorVersion)

    @property
    def name(self) -> str:
        return self.__name

    @property
    def version(self) -> NumericVersionVector:
        return self.__version

    def to_string(self) -> str:
        if self.__version is not None:
            return self.__name + " " + str(self.__version)
        return self.__name

    def __str__(self) -> str:
        return self.to_string()