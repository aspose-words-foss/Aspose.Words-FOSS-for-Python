from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
else:
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')


class Ole2StreamBase(ABC):
    Ole10NativeStreamName: str = "\x01Ole10Native"
    OcxNameStreamName: str = "\x03OCXNAME"
    ObjInfoStreamName: str = "\x03ObjInfo"
    PrintStreamName: str = "\x03PRINT"
    OcxDataStreamName: str = "\x03OCXDATA"
    CompObjStreamName: str = "\x01CompObj"
    LinkInfoStreamName: str = "\x03LinkInfo"
    AttachDescStreamName: str = "AttachDesc"
    OleStreamName: str = "\x01Ole"
    MetaStreamName: str = "\x03META"
    PicStreamName: str = "\x03PIC"

    @property
    @abstractmethod
    def name(self) -> str:
        raise NotImplementedError

    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...

    def write(self, storage: MemoryStorage | BinaryWriter, /) -> None:
        if isinstance(storage, MemoryStorage):
            stream = MemoryStream()
            self.write(BinaryWriter(stream))
            storage[self.name] = stream
        else:
            raise NotImplementedError