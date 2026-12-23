from __future__ import annotations

from typing import overload

from dotnet.collections import SortedList
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import dictionaryextension
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.ss.memorystoragenamecomparer import MemoryStorageNameComparer
else:
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MemoryStorageNameComparer = _lazy_import(globals(), 'MemoryStorageNameComparer', 'aspose.foundation.ss.memorystoragenamecomparer', 'MemoryStorageNameComparer')


class MemoryStorage(SortedList):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, clsid: str, /) -> None: ...
    def __init__(self, clsid: str = ..., /) -> None:
        super().__init__(MemoryStorageNameComparer())
        if clsid is ...:
            clsid = '00000000-0000-0000-0000-000000000000'  # Guid.Empty
        self.__clsid: str = clsid

    @overload
    def add(self, name: str, stream: MemoryStream, /) -> None: ...
    @overload
    def add(self, name: str, storage: MemoryStorage, /) -> None: ...
    def add(self, name: str, stream: MemoryStream | MemoryStorage, /) -> None:
        super().add(name, stream)

    @property
    def clsid(self) -> str:
        return self.__clsid

    @clsid.setter
    def clsid(self, value: str) -> None:
        self.__clsid = value

    def fetch_storage(self, name: str) -> MemoryStorage:
        result = self.get_storage_safe(name)
        if result is None:
            raise InvalidOperationException(
                "Cannot find storage '{0}'.".format('' if name is None else name))
        return result

    def fetch_stream(self, name: str) -> MemoryStream:
        result = self.get_stream_zero_positioned(name)
        if result is None:
            raise InvalidOperationException(
                "Cannot find stream '{0}' in the storage.".format(
                    '' if name is None else name))
        return result

    def get_by_index(self, index: int) -> object:
        return self.values[index]

    def get_key(self, index: int) -> str:
        return self.keys[index]

    def get_storage_safe(self, name: str) -> MemoryStorage:
        result = dictionaryextension.get_value_or_null(self, name)
        return result if isinstance(result, MemoryStorage) else None

    def get_stream_safe(self, name: str) -> MemoryStream:
        result = dictionaryextension.get_value_or_null(self, name)
        return result if isinstance(result, MemoryStream) else None

    def get_stream_zero_positioned(self, name: str) -> MemoryStream:
        result = dictionaryextension.get_value_or_null(self, name)
        memory_stream = result if isinstance(result, MemoryStream) else None
        if memory_stream is not None:
            memory_stream.position = 0
        return memory_stream