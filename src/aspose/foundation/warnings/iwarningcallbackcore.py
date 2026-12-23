from __future__ import annotations
from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.warnings.warningsourcecore import WarningSourceCore
    from aspose.foundation.warnings.warningtypecore import WarningTypeCore


class IWarningCallbackCore(ABC):
    @overload
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, description: str, /) -> None: ...
    @overload
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, format: str, formatArgument: object, /) -> None: ...
    @overload
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, format: str, arg0: object, arg1: object, /) -> None: ...
    @abstractmethod
    def warn(self, warningType: WarningTypeCore, source: WarningSourceCore, description: str, formatArgument: object = ..., arg1: object = ..., /) -> None:
        raise NotImplementedError