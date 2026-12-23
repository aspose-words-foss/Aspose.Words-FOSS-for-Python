from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction
    from aspose.words_foss.model.loading.resourceloadingargs import ResourceLoadingArgs


class IResourceLoadingCallback(ABC):
    @abstractmethod
    def resource_loading(self, args: ResourceLoadingArgs) -> ResourceLoadingAction:
        raise NotImplementedError