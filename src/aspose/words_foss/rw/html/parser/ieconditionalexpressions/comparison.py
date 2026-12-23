from __future__ import annotations
from aspose.words_foss.rw.html.parser.conditionalexpression import ConditionalExpression
from aspose.foundation.base import debug
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation import ComparisonOperation
    from aspose.words_foss.rw.html.parser.ieconditionalexpressions.versionvector import VersionVector
    from aspose.words_foss.rw.html.parser.features import Features
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
else:
    ComparisonOperation = _lazy_import(globals(), 'ComparisonOperation', 'aspose.words_foss.rw.html.parser.ieconditionalexpressions.comparisonoperation', 'ComparisonOperation')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class Comparison(ConditionalExpression):
    def __init__(self, operation: ComparisonOperation, feature: str, version: VersionVector) -> None:
        super().__init__()
        # Debug build: the asserts run before the fields are set, so the
        # operation reads as its default value, 0, as in C#.
        self.__operation: ComparisonOperation = operation
        self.__feature: str = feature
        self.__version: VersionVector = version

    @property
    def is_subexpression(self) -> bool:
        return False

    def matches(self, features: Features) -> bool:
        feature = features.get(self.__feature)
        if feature is None:
            # Feature is unavailable.
            return False
        if self.__version is None:
            # If no version is specified, we are not interested in a specific version of the feature.
            # We only check if the feature is available at all.
            return True
        if feature.version is None:
            # The feature is available but has no specific version. Since we are interested in a specific version of
            # the feature, the check fails.
            return False
        # Compare actual and requested versions of the feature.
        return feature.version.compare_to(self.__version, self.__operation)

    def to_string(self) -> str:
        result = StringBuilder()

        if self.__operation == ComparisonOperation.Greater:
            operation = "gt"
        elif self.__operation == ComparisonOperation.GreaterOrEqual:
            operation = "gte"
        elif self.__operation == ComparisonOperation.Less:
            operation = "lt"
        elif self.__operation == ComparisonOperation.LessOrEqual:
            operation = "lte"
        else:
            operation = ""
        result.append(operation)

        if operation:
            result.append(" ")
        result.append(self.__feature)

        if self.__version is not None:
            result.append(" ")
            result.append(str(self.__version))

        return result.to_string()

    def __str__(self) -> str:
        return self.to_string()