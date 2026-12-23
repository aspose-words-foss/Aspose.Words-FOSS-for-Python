from __future__ import annotations
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.loading.resourcetype import ResourceType


class ResourceLoadingArgs:
    def __init__(self, absoluteUri: str, originalUri: str, resourceType: ResourceType) -> None:
        self.__data: list[int] = None
        self.__original_uri: str = originalUri
        self.__resource_type: ResourceType = resourceType
        self.__uri: str = absoluteUri

    def get_data(self) -> list[int]:
        return self.__data

    @property
    def is_data_empty(self) -> bool:
        return (self.__data is None) or (len(self.__data) == 0)

    @property
    def original_uri(self) -> str:
        return self.__original_uri

    @property
    def resource_type(self) -> ResourceType:
        return self.__resource_type

    def set_data(self, data: list[int]) -> None:
        if isinstance(data, (bytes, bytearray, memoryview)):
            data = list(data)
        self.__data = data

    @property
    def uri(self) -> str:
        return self.__uri

    @uri.setter
    def uri(self, value: str) -> None:
        self.__uri = value


from inspect import getattr_static as _static

ResourceLoadingArgs.__init__ = _api.keywords(_static(ResourceLoadingArgs, '__init__'), False, [['absoluteUri', 'originalUri', 'resourceType']])
