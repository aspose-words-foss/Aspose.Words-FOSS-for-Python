from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docbinarywriter
    from aspose.foundation.base import stringutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
else:
    docbinarywriter = _lazy_import(globals(), 'docbinarywriter', 'aspose.words_foss.model.nrx', 'docbinarywriter')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')


class LinkInfoStream(Ole2StreamBase):
    @overload
    def __init__(self, topicName: str, itemName: str, /) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    def __init__(self, topicName: str | BinaryReader, itemName: str = ..., /) -> None:
        self.__topic_name: str
        self.__item_name: str
        if isinstance(topicName, BinaryReader):
            reader = topicName
            topic_name_length = reader.read_int_16()
            self.__topic_name = Encoding.get_encoding(1251).get_string(reader.read_bytes(topic_name_length))
            self.__topic_name = self.__topic_name.strip('\0')

            item_name_length = reader.read_int_16()
            self.__item_name = Encoding.get_encoding(1251).get_string(reader.read_bytes(item_name_length))
            self.__item_name = self.__item_name.strip('\0')

            # Seems here is Unicode marker 0xccccbbbb and the same TopicName/ItemName in Unicode.
        else:
            self.__topic_name = topicName
            self.__item_name = itemName

    @property
    def item_name(self) -> str:
        return self.__item_name

    @property
    def name(self) -> str:
        return Ole2StreamBase.LinkInfoStreamName

    @staticmethod
    def read(storage: MemoryStorage) -> LinkInfoStream:
        if storage.contains_key(Ole2StreamBase.LinkInfoStreamName):
            return LinkInfoStream(
                BinaryReader(storage.get_stream_zero_positioned(Ole2StreamBase.LinkInfoStreamName))
            )
        return None

    @property
    def topic_name(self) -> str:
        return self.__topic_name

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return
        docbinarywriter.write_ansi_string(
            writer,
            self.__topic_name if stringutil.has_chars(self.__topic_name) else "",
            1251,
            True,
        )
        docbinarywriter.write_ansi_string(
            writer,
            self.__item_name if stringutil.has_chars(self.__item_name) else "",
            1251,
            True,
        )