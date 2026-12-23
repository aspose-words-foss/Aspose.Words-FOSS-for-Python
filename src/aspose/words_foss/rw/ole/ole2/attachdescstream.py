from __future__ import annotations

from typing import overload

from aspose.words_foss.rw.ole.ole2.ole2streambase import Ole2StreamBase
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import NotImplementedException
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')


class AttachDescStream(Ole2StreamBase):
    __undocumented_message_version: int = 0x0100
    __rights_managed_message_version: int = 0x0203

    def __init__(self, stream: MemoryStream) -> None:
        stream.position = 0

        self.__reader: BinaryReader = BinaryReader(stream)
        self.__ansi_extension: str = None
        self.__unicode_extension: str = None
        self.__ansi_file_name: str = None
        self.__unicode_file_name: str = None

        version = self.__reader.read_u_int_16()

        # Stop reading if stream version is unknown.
        if not AttachDescStream.is_supported_version(version):
            return

        self.read_ansi_string()  # ansiLongPathName
        self.read_ansi_string()  # ansiPathName
        self.read_ansi_string()  # ansiDisplayName
        self.read_ansi_string()  # ansiLongFileName
        self.__ansi_file_name = self.read_ansi_string()

        self.__ansi_extension = self.read_ansi_string()

        self.__reader.read_bytes(8)  # creationTime
        self.__reader.read_bytes(8)  # lastModifiedTime
        self.__reader.read_int_32()  # attachMethod

        if version == AttachDescStream.__rights_managed_message_version:
            self.read_unicode_string()  # contentId
            self.read_unicode_string()  # contentLocation
            self.read_unicode_string()  # unicodeLongPathName

            self.read_unicode_string()  # unicodePathName
            self.read_unicode_string()  # unicodeDisplayName
            self.read_unicode_string()  # unicodeLongFileName
            self.__unicode_file_name = self.read_unicode_string()

            self.__unicode_extension = self.read_unicode_string()

            self.read_unicode_string()  # imagePreviewSmall
            self.read_unicode_string()  # imagePreviewMedium
            self.read_unicode_string()  # imagePreviewLarge

            self.__reader.read_int_32()  # rendered
            self.__reader.read_int_32()  # flags


    @property
    def extension(self) -> str:
        return self.__unicode_extension if stringutil.has_chars(self.__unicode_extension) else self.__ansi_extension

    @property
    def file_name(self) -> str:
        return self.__unicode_file_name if stringutil.has_chars(self.__unicode_file_name) else self.__ansi_file_name

    @staticmethod
    def is_supported_version(version: int) -> bool:
        return (version == AttachDescStream.__rights_managed_message_version) or (version == AttachDescStream.__undocumented_message_version)

    @property
    def name(self) -> str:
        return Ole2StreamBase.AttachDescStreamName

    @staticmethod
    def read(storage: MemoryStorage) -> AttachDescStream:
        if storage.contains_key(Ole2StreamBase.AttachDescStreamName):
            return AttachDescStream(storage.get_stream_zero_positioned(Ole2StreamBase.AttachDescStreamName))
        return None

    def read_ansi_string(self) -> str:
        length = self.__reader.read_byte()
        return Encoding.get_encoding(1251).get_string(self.__reader.read_bytes(length)) if length > 0 else ""

    def read_unicode_string(self) -> str:
        length = self.__reader.read_byte()
        return Encoding.unicode.get_string(self.__reader.read_bytes(length * 2)) if length > 0 else ""

    @overload
    def write(self, writer: BinaryWriter, /) -> None: ...
    @overload
    def write(self, storage: MemoryStorage, /) -> None: ...
    def write(self, writer: BinaryWriter | MemoryStorage, /) -> None:
        if isinstance(writer, MemoryStorage):
            Ole2StreamBase.write(self, writer)
            return
        # AM. We never write this so implementation is postponed.
        raise NotImplementedException()