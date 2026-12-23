from __future__ import annotations

from typing import overload

from dotnet.collections import SortedList
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.compoundstream import CompoundStream
    from aspose.foundation.collections import dictionaryextension
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.ss.memorystoragenamecomparer import MemoryStorageNameComparer
else:
    CompoundStream = _lazy_import(globals(), 'CompoundStream', 'aspose.foundation.ss.compoundstream', 'CompoundStream')
    dictionaryextension = _lazy_import(globals(), 'dictionaryextension', 'aspose.foundation.collections', 'dictionaryextension')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    MemoryStorageNameComparer = _lazy_import(globals(), 'MemoryStorageNameComparer', 'aspose.foundation.ss.memorystoragenamecomparer', 'MemoryStorageNameComparer')


class CompoundStorage(SortedList):
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, clsid: str, /) -> None: ...

    def __init__(self, clsid: str = ..., /) -> None:
        super().__init__(MemoryStorageNameComparer())
        if clsid is ...:
            clsid = '00000000-0000-0000-0000-000000000000'
        self.__clsid = clsid

    @overload
    def add(self, name: str, stream: CompoundStream, /) -> None: ...

    @overload
    def add(self, name: str, storage: CompoundStorage, /) -> None: ...

    def add(self, name: str, stream: CompoundStream | CompoundStorage, /) -> None:
        super().add(name, stream)

    @property
    def clsid(self) -> str:
        return self.__clsid

    @clsid.setter
    def clsid(self, value: str) -> None:
        self.__clsid = value

    def fetch_storage(self, name: str) -> CompoundStorage:
        result = self.get_storage(name)
        if result is None:
            text = '' if name is None else name
            raise InvalidOperationException(f"Cannot find storage '{text}'.")
        return result

    def fetch_stream(self, name: str) -> CompoundStream:
        result = self.get_stream(name)
        if result is None:
            text = '' if name is None else name
            raise InvalidOperationException(f"Cannot find stream '{text}' in the storage.")
        return result

    def get_storage(self, name: str) -> CompoundStorage:
        result = dictionaryextension.get_value_or_null(self, name)
        return result if isinstance(result, CompoundStorage) else None

    def get_stream(self, name: str) -> CompoundStream:
        result = dictionaryextension.get_value_or_null(self, name)
        compound_stream = result if isinstance(result, CompoundStream) else None
        if compound_stream is not None:
            compound_stream.position = 0
        return compound_stream