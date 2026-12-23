from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from aspose.words_foss.rw.ole.ole2.odtclipboardformat import OdtClipboardFormat
    from aspose.words_foss.rw.ole.ole2.odtpersist1 import OdtPersist1
    from aspose.words_foss.rw.ole.ole2.odtpersist2 import OdtPersist2
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    OdtClipboardFormat = _lazy_import(globals(), 'OdtClipboardFormat', 'aspose.words_foss.rw.ole.ole2.odtclipboardformat', 'OdtClipboardFormat')
    OdtPersist1 = _lazy_import(globals(), 'OdtPersist1', 'aspose.words_foss.rw.ole.ole2.odtpersist1', 'OdtPersist1')
    OdtPersist2 = _lazy_import(globals(), 'OdtPersist2', 'aspose.words_foss.rw.ole.ole2.odtpersist2', 'OdtPersist2')


class ObjInfoStream(Ole2StreamBase):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, reader: BinaryReader, /) -> None: ...
    def __init__(self, reader: BinaryReader = ..., /) -> None:
        self.__flags_1 = OdtPersist1.None_
        self.__flags_2 = OdtPersist2.None_
        self.__clipboard_format = OdtClipboardFormat.None_
        if reader is ...:
            return
        self.__flags_1 = OdtPersist1(reader.read_u_int_16())
        self.__clipboard_format = OdtClipboardFormat(reader.read_u_int_16())
        # According to spec this member does not exist if the ObjInfo stream is not large enough to accommodate it.
        if streamutil.has_enough_bytes_to_read(reader, 2):
            self.__flags_2 = OdtPersist2(reader.read_u_int_16() & 0x0F)

    @staticmethod
    def default_control() -> ObjInfoStream:
        obj_info_stream = ObjInfoStream()
        obj_info_stream.__flags_1 = OdtPersist1.RecomposeOnResize | OdtPersist1.Ocx
        obj_info_stream.__flags_2 = OdtPersist2.QueriedEmf
        obj_info_stream.__clipboard_format = OdtClipboardFormat.Metafile
        return obj_info_stream

    @staticmethod
    def default_object(isIcon: bool, isLink: bool) -> ObjInfoStream:
        obj_info_stream = ObjInfoStream()
        icon_flag = OdtPersist1.Icon if isIcon else OdtPersist1.None_
        link_flag = OdtPersist1.Link if isLink else OdtPersist1.None_
        obj_info_stream.__flags_1 = icon_flag | link_flag
        obj_info_stream.__flags_2 = OdtPersist2.Emf
        obj_info_stream.__clipboard_format = OdtClipboardFormat.Metafile
        return obj_info_stream

    @property
    def flags_1(self) -> OdtPersist1:
        return self.__flags_1

    @flags_1.setter
    def flags_1(self, value: OdtPersist1) -> None:
        self.__flags_1 = value

    @property
    def flags_2(self) -> OdtPersist2:
        return self.__flags_2

    @flags_2.setter
    def flags_2(self, value: OdtPersist2) -> None:
        self.__flags_2 = value

    @property
    def is_icon(self) -> bool:
        return (self.__flags_1 & OdtPersist1.Icon) != 0

    @is_icon.setter
    def is_icon(self, value: bool) -> None:
        if value:
            self.__flags_1 = self.__flags_1 | OdtPersist1.Icon
        else:
            self.__flags_1 = OdtPersist1(int(self.__flags_1) & ~int(OdtPersist1.Icon))

    @property
    def name(self) -> str:
        return Ole2StreamBase.ObjInfoStreamName

    @staticmethod
    def read(storage: MemoryStorage) -> ObjInfoStream:
        if not storage.contains_key(Ole2StreamBase.ObjInfoStreamName):
            return None
        # WORDSJAVA-2266 The resilience against a zero length stream.
        memory_stream = storage.get_stream_zero_positioned(Ole2StreamBase.ObjInfoStreamName)
        if memory_stream.length == 0:
            return None
        return ObjInfoStream(BinaryReader(memory_stream))

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return
        writer.write_u_int_16(int(self.__flags_1) & 0xFFFF)
        writer.write_u_int_16(int(self.__clipboard_format) & 0xFFFF)
        writer.write_u_int_16(int(self.__flags_2) & 0xFFFF)