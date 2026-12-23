from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.loading.resourceloadingaction import ResourceLoadingAction


class ResourceLoadResult:
    def __init__(self, resourceBytes: list[int], action: ResourceLoadingAction) -> None:
        self.__resource_bytes: list[int] = resourceBytes
        self.__loading_action: ResourceLoadingAction = action

    @property
    def loading_action(self) -> ResourceLoadingAction:
        return self.__loading_action

    @property
    def resource_bytes(self) -> list[int]:
        return self.__resource_bytes