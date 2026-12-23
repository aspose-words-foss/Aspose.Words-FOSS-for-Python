from __future__ import annotations

import datetime
from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.nrx import docbinaryreader
    from aspose.words_foss.rw.ole.moniker import monikerstream
    from aspose.foundation.base import datetimeutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.ole.moniker.filemoniker import FileMoniker
    from aspose.words_foss.rw.ole.moniker.monikerbase import MonikerBase
    from aspose.words_foss.model.drawing.ole.core.oleobjecttype import OleObjectType
    from aspose.words_foss.rw.ole.moniker.urlmoniker import UrlMoniker
else:
    docbinaryreader = _lazy_import(globals(), 'docbinaryreader', 'aspose.words_foss.model.nrx', 'docbinaryreader')
    monikerstream = _lazy_import(globals(), 'monikerstream', 'aspose.words_foss.rw.ole.moniker', 'monikerstream')
    datetimeutil = _lazy_import(globals(), 'datetimeutil', 'aspose.foundation.base', 'datetimeutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    FileMoniker = _lazy_import(globals(), 'FileMoniker', 'aspose.words_foss.rw.ole.moniker.filemoniker', 'FileMoniker')
    OleObjectType = _lazy_import(globals(), 'OleObjectType', 'aspose.words_foss.model.drawing.ole.core.oleobjecttype', 'OleObjectType')
    UrlMoniker = _lazy_import(globals(), 'UrlMoniker', 'aspose.words_foss.rw.ole.moniker.urlmoniker', 'UrlMoniker')


_EMPTY_GUID = "00000000-0000-0000-0000-000000000000"
_FILE_TIME_EPOCH = datetime.datetime(1601, 1, 1)


def _guid_from_bytes(data: list[int]) -> str:
    raw = bytes(data[0:16])
    first = int.from_bytes(raw[0:4], "little")
    second = int.from_bytes(raw[4:6], "little")
    third = int.from_bytes(raw[6:8], "little")
    return "{:08x}-{:04x}-{:04x}-{}-{}".format(
        first, second, third, raw[8:10].hex(), raw[10:16].hex()
    )


def _guid_to_bytes(guid: str) -> list[int]:
    text = guid.replace("-", "").replace("{", "").replace("}", "")
    raw = bytes.fromhex(text)
    head = raw[0:4][::-1] + raw[4:6][::-1] + raw[6:8][::-1]
    return list(head + raw[8:16])


def _from_file_time_utc(file_time: int) -> datetime.datetime:
    return _FILE_TIME_EPOCH + datetime.timedelta(microseconds=file_time // 10)


class OleStream(Ole2StreamBase):
    @overload
    def __init__(self, objectType: OleObjectType, /) -> None: ...
    @overload
    def __init__(self, stream: MemoryStream, /) -> None: ...
    def __init__(self, objectType: OleObjectType | MemoryStream, /) -> None:
        super().__init__()
        self.__path = None
        self.__cls_id = _EMPTY_GUID
        self.__absolute_source_moniker = None
        self.__object_type = None
        self.__local_update_time = datetime.datetime.min
        self.__local_check_update_time = datetime.datetime.min
        self.__remote_update_time = datetime.datetime.min
        if not isinstance(objectType, MemoryStream):
            self.__object_type = objectType
            self.__local_update_time = datetime.datetime.now()
            self.__local_check_update_time = datetime.datetime.now()
            self.__remote_update_time = datetime.datetime.now()
            return
        stream = objectType
        reader = BinaryReader(stream)

        version = reader.read_int_32()

        flags = reader.read_int_32()

        self.__object_type = OleObjectType.Linked if flags == 0x00000001 else OleObjectType.Embedded

        # Skip unused OLEUPDATE.
        reader.read_int_32()

        reserved1 = reader.read_int_32()

        # ReservedMoniker, ignored.
        moniker_size = reader.read_int_32()
        monikerstream.read(reader, moniker_size)

        # Below should be only present for Linked object.
        if self.__object_type == OleObjectType.Linked:
            # RelativeSourceMoniker, ignored.
            moniker_size = reader.read_int_32()
            monikerstream.read(reader, moniker_size)

            moniker_size = reader.read_int_32()
            self.__absolute_source_moniker = monikerstream.read(reader, moniker_size)

            clsid_indicator = reader.read_int_32()
            self.__cls_id = _guid_from_bytes(reader.read_bytes(16))

            # Skip unused reservedDisplayName.
            docbinaryreader.read_w_char_with_length_bytes(reader)
            # Skip unused reserved.
            reader.read_int_32()

            self.__local_update_time = _from_file_time_utc(reader.read_int_64())
            self.__local_check_update_time = _from_file_time_utc(reader.read_int_64())
            self.__remote_update_time = _from_file_time_utc(reader.read_int_64())

        path_moniker = self.__absolute_source_moniker if isinstance(self.__absolute_source_moniker, FileMoniker) else None

        if path_moniker is not None:
            self.__path = path_moniker.unicode_path if stringutil.has_chars(path_moniker.unicode_path) else path_moniker.ansi_path

    @property
    def cls_id(self) -> str:
        return self.__cls_id

    @cls_id.setter
    def cls_id(self, value: str) -> None:
        self.__cls_id = value

    @staticmethod
    def is_valid_object_type(objectType: OleObjectType) -> bool:
        return (objectType == OleObjectType.Linked) or (objectType == OleObjectType.Embedded)

    @property
    def local_check_update_time(self) -> datetime.datetime:
        return self.__local_check_update_time

    @local_check_update_time.setter
    def local_check_update_time(self, value: datetime.datetime) -> None:
        self.__local_check_update_time = value

    @property
    def local_update_time(self) -> datetime.datetime:
        return self.__local_update_time

    @local_update_time.setter
    def local_update_time(self, value: datetime.datetime) -> None:
        self.__local_update_time = value

    @property
    def name(self) -> str:
        return Ole2StreamBase.OleStreamName

    @property
    def object_type(self) -> OleObjectType:
        return self.__object_type

    @property
    def path(self) -> str:
        return self.__path

    @path.setter
    def path(self, value: str) -> None:
        self.__path = value

    @staticmethod
    def read(storage: MemoryStorage) -> OleStream:
        if storage.contains_key(Ole2StreamBase.OleStreamName):
            return OleStream(storage.get_stream_zero_positioned(Ole2StreamBase.OleStreamName))
        return None

    @property
    def remote_update_time(self) -> datetime.datetime:
        return self.__remote_update_time

    @remote_update_time.setter
    def remote_update_time(self, value: datetime.datetime) -> None:
        self.__remote_update_time = value

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return

        # Version
        writer.write_int_32(0x02000001)

        writer.write_int_32(0x01 if self.__object_type == OleObjectType.Linked else 0x00)

        # LinkUpdateOptions
        writer.write_int_32(0x00000002)

        # Reserved1
        writer.write_int_32(0x00)

        # ReservedMonikerStreamSize. We don't write this moniker.
        writer.write_int_32(0x00)

        if self.__object_type == OleObjectType.Linked:
            # RelativeSourceMonikerStreamSize. We don't write this moniker.
            writer.write_int_32(0x00)

            # prepare AbsoluteSourceMoniker
            moniker: MonikerBase
            if uriutil.is_href_with_scheme(self.__path):
                # WORDSNET-16067 If link to URI resources, MS Word inserts UrlMoniker
                moniker = UrlMoniker(self.__path)
            else:
                # For local files seems that we can skip AnsiPath and set only UnicodePath.
                file_moniker = FileMoniker()
                file_moniker.unicode_path = self.__path
                moniker = file_moniker
            monikerstream.write(writer, moniker)

            # ClsidIndicator
            writer.write_int_32(-1)

            # ClsId
            writer.write_bytes(_guid_to_bytes(self.__cls_id))

            # ReservedDisplayName
            writer.write_int_32(0x00)

            # Reserved2
            writer.write_int_32(0x00)

            # LocalUpdateTime
            writer.write_int_64(datetimeutil.to_file_time_utc(self.__local_update_time, None))

            # LocalCheckUpdateTime
            writer.write_int_64(datetimeutil.to_file_time_utc(self.__local_check_update_time, None))

            # RemoteUpdateTime
            writer.write_int_64(datetimeutil.to_file_time_utc(self.__remote_update_time, None))