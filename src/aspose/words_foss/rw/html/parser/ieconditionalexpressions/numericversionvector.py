from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.html.parser.ieconditionalexpressions.versionvector import VersionVector
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation import ComparisonOperation
    from dotnet.exceptions import InvalidOperationException
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    ComparisonOperation = _lazy_import(globals(), 'ComparisonOperation', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation', 'ComparisonOperation')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class NumericVersionVector(VersionVector):
    @overload
    def __init__(self, major: int, /) -> None: ...

    @overload
    def __init__(self, major: int, minor: int, /) -> None: ...

    def __init__(self, major: int, minor: int = ..., /) -> None:
        if minor is ...:
            self.__major = major
            self.__minor = -1
        else:
            self.__major = major
            self.__minor = minor

    @overload
    def compare_to(self, other: VersionVector, operation: ComparisonOperation, /) -> bool: ...

    @overload
    def compare_to(self, other: "NumericVersionVector", /) -> int: ...

    def compare_to(self, other: "VersionVector | NumericVersionVector", operation: ComparisonOperation = ..., /) -> "bool | int":
        if operation is ...:
            # Minor parts are considered only if both vectors have a minor part.
            result = (self.__major > other.__major) - (self.__major < other.__major)
            if result == 0 and self.has_minor_part and other.has_minor_part:
                result = (self.__minor > other.__minor) - (self.__minor < other.__minor)
            return result

        other_as_numeric_vector = other if isinstance(other, NumericVersionVector) else None
        if other_as_numeric_vector is None:
            # Cannot compare unsupported types of version vectors.
            return False

        compare_result = self.compare_to(other_as_numeric_vector)
        if operation == ComparisonOperation.Equal:
            return compare_result == 0
        if operation == ComparisonOperation.Greater:
            return compare_result > 0
        if operation == ComparisonOperation.GreaterOrEqual:
            return compare_result >= 0
        if operation == ComparisonOperation.Less:
            return compare_result < 0
        if operation == ComparisonOperation.LessOrEqual:
            return compare_result <= 0
        # Unknown comparison operation.
        raise InvalidOperationException()

    @property
    def has_minor_part(self) -> bool:
        return self.__minor >= 0

    def to_string(self) -> str:
        result = formatterpal.int_to_str(self.__major)
        if self.has_minor_part:
            result += "." + formatterpal.int_to_str(self.__minor)
        return result

    def __str__(self) -> str:
        return self.to_string()
