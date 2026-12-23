from __future__ import annotations

from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.outlines.dmldashtype import DmlDashType


class DmlDash(ABC):
    @abstractmethod
    def clone(self) -> DmlDash:
        raise NotImplementedError

    @property
    @abstractmethod
    def dash_type(self) -> DmlDashType:
        raise NotImplementedError