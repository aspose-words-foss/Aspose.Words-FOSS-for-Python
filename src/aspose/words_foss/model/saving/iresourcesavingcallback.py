from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.saving.resourcesavingargs import ResourceSavingArgs


class IResourceSavingCallback(ABC):
    @abstractmethod
    def resource_saving(self, args: ResourceSavingArgs) -> None:
        raise NotImplementedError