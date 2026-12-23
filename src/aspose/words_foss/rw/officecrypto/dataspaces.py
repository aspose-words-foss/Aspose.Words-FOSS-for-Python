from __future__ import annotations
import typing

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io import streamutil
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from aspose.words_foss.rw.officecrypto.dataspacemapentry import DataSpaceMapEntry
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.rw.officecrypto.ecma376agileencryption import Ecma376AgileEncryption
    from aspose.words_foss.rw.officecrypto.ecma376standardencryption import Ecma376StandardEncryption
    from aspose.words_foss.rw.officecrypto.encryptionversioninfo import EncryptionVersionInfo
    from aspose.words_foss.rw.officecrypto.iecma376encryption import IEcma376Encryption
    from aspose.words_foss.model.document.unsupportedfileformatexception import UnsupportedFileFormatException
else:
    streamutil = _lazy_import(globals(), 'streamutil', 'aspose.foundation.io', 'streamutil')
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    DataSpaceMapEntry = _lazy_import(globals(), 'DataSpaceMapEntry', 'aspose.words_foss.rw.officecrypto.dataspacemapentry', 'DataSpaceMapEntry')
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    Ecma376AgileEncryption = _lazy_import(globals(), 'Ecma376AgileEncryption', 'aspose.words_foss.rw.officecrypto.ecma376agileencryption', 'Ecma376AgileEncryption')
    Ecma376StandardEncryption = _lazy_import(globals(), 'Ecma376StandardEncryption', 'aspose.words_foss.rw.officecrypto.ecma376standardencryption', 'Ecma376StandardEncryption')
    EncryptionVersionInfo = _lazy_import(globals(), 'EncryptionVersionInfo', 'aspose.words_foss.rw.officecrypto.encryptionversioninfo', 'EncryptionVersionInfo')
    UnsupportedFileFormatException = _lazy_import(globals(), 'UnsupportedFileFormatException', 'aspose.words_foss.model.document.unsupportedfileformatexception', 'UnsupportedFileFormatException')


class DataSpaces:
    __version_stream_name: str = "Version"
    __version: list[int] = [
    60, 0, 0, 0, 77, 0, 105, 0, 99, 0, 114, 0, 111, 0, 115, 0, 111, 0, 102, 0, 116, 0, 46, 0, 67, 0,
    111, 0, 110, 0, 116, 0, 97, 0, 105, 0, 110, 0, 101, 0, 114, 0, 46, 0, 68, 0, 97, 0, 116, 0, 97,
    0, 83, 0, 112, 0, 97, 0, 99, 0, 101, 0, 115, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0,
]
    __static_data_space_map: list[int] = [
    8, 0, 0, 0, 1, 0, 0, 0, 104, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 32, 0, 0, 0, 69, 0, 110, 0, 99, 0,
    114, 0, 121, 0, 112, 0, 116, 0, 101, 0, 100, 0, 80, 0, 97, 0, 99, 0, 107, 0, 97, 0, 103, 0, 101,
    0, 50, 0, 0, 0, 83, 0, 116, 0, 114, 0, 111, 0, 110, 0, 103, 0, 69, 0, 110, 0, 99, 0, 114, 0,
    121, 0, 112, 0, 116, 0, 105, 0, 111, 0, 110, 0, 68, 0, 97, 0, 116, 0, 97, 0, 83, 0, 112, 0, 97,
    0, 99, 0, 101, 0, 0, 0,
]
    __strong_encryption_data_space: list[int] = [
    8, 0, 0, 0, 1, 0, 0, 0, 50, 0, 0, 0, 83, 0, 116, 0, 114, 0, 111, 0, 110, 0, 103, 0, 69, 0, 110,
    0, 99, 0, 114, 0, 121, 0, 112, 0, 116, 0, 105, 0, 111, 0, 110, 0, 84, 0, 114, 0, 97, 0, 110, 0,
    115, 0, 102, 0, 111, 0, 114, 0, 109, 0, 0, 0,
]
    __g_0006_primary: list[int] = [
    88, 0, 0, 0, 1, 0, 0, 0, 76, 0, 0, 0, 123, 0, 70, 0, 70, 0, 57, 0, 65, 0, 51, 0, 70, 0, 48, 0,
    51, 0, 45, 0, 53, 0, 54, 0, 69, 0, 70, 0, 45, 0, 52, 0, 54, 0, 49, 0, 51, 0, 45, 0, 66, 0, 68,
    0, 68, 0, 53, 0, 45, 0, 53, 0, 65, 0, 52, 0, 49, 0, 67, 0, 49, 0, 68, 0, 48, 0, 55, 0, 50, 0,
    52, 0, 54, 0, 125, 0, 78, 0, 0, 0, 77, 0, 105, 0, 99, 0, 114, 0, 111, 0, 115, 0, 111, 0, 102, 0,
    116, 0, 46, 0, 67, 0, 111, 0, 110, 0, 116, 0, 97, 0, 105, 0, 110, 0, 101, 0, 114, 0, 46, 0, 69,
    0, 110, 0, 99, 0, 114, 0, 121, 0, 112, 0, 116, 0, 105, 0, 111, 0, 110, 0, 84, 0, 114, 0, 97, 0,
    110, 0, 115, 0, 102, 0, 111, 0, 114, 0, 109, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0,
]

    def __init__(self, fs: FileSystem) -> None:
        self.__fs: FileSystem = fs
        self.__data_spaces: MemoryStorage = fs.root.get_storage_safe("\u0006DataSpaces")
        if self.__data_spaces is not None:
            self.verify_data_spaces_version()
            self.read_data_space_map()

    def decrypt(self, password: str) -> MemoryStream:
        if self.__data_spaces is not None:
            self.verify_ecma_376_encryption_transform()

        encryption_info = self.__fs.root.fetch_stream("EncryptionInfo")
        encrypted_package = self.__fs.root.fetch_stream("EncryptedPackage")

        encryption = DataSpaces.get_encryption(encryption_info)

        decrypted_data = MemoryStream()
        encryption.decrypt(encryption_info, encrypted_package, decrypted_data, password)
        return decrypted_data

    @staticmethod
    def encrypt(stream: typing.IO[bytes], password: str) -> FileSystem:
        fs = FileSystem("00000000-0000-0000-0000-000000000000")
        DataSpaces.init_data_spaces(fs)

        encryption: IEcma376Encryption = Ecma376StandardEncryption()

        encryption_info = MemoryStream()
        encrypted_package = MemoryStream()
        encryption.encrypt(encryption_info, stream, encrypted_package, password)

        fs.root.add("EncryptionInfo", encryption_info)
        fs.root.add("EncryptedPackage", encrypted_package)
        return fs

    @staticmethod
    def get_encryption(encryptionInfo: typing.IO[bytes]) -> IEcma376Encryption:
        reader = BinaryReader(encryptionInfo)
        version_info = reader.read_int_32()

        encryption: IEcma376Encryption
        if version_info in (EncryptionVersionInfo.Standard, EncryptionVersionInfo.Standard2010):
            encryption = Ecma376StandardEncryption()
        elif version_info in (EncryptionVersionInfo.Extensible, EncryptionVersionInfo.Extensible2010):
            raise UnsupportedFileFormatException(
                "The document is encrypted using the Extensible Encryption and this is not currently supported.")
        elif version_info == EncryptionVersionInfo.Agile:
            encryption = Ecma376AgileEncryption()
        else:
            raise InvalidOperationException("Unexpected encryption version.")

        encryptionInfo.seek(0)
        return encryption

    @staticmethod
    def init_data_spaces(fs: FileSystem) -> None:
        data_space_info = MemoryStorage()
        data_space_info.add("StrongEncryptionDataSpace", MemoryStream(DataSpaces.__strong_encryption_data_space))

        strong_encryption_transform = MemoryStorage()
        strong_encryption_transform.add("\u0006Primary", MemoryStream(DataSpaces.__g_0006_primary))
        transform_info = MemoryStorage()
        transform_info.add("StrongEncryptionTransform", strong_encryption_transform)

        data_spaces = MemoryStorage()

        data_spaces.add("DataSpaceInfo", data_space_info)
        data_spaces.add("DataSpaceMap", MemoryStream(DataSpaces.__static_data_space_map))
        data_spaces.add("Version", MemoryStream(DataSpaces.__version))
        data_spaces.add("TransformInfo", transform_info)

        fs.root.add("\u0006DataSpaces", data_spaces)

    def is_encrypted_ecma_376(self) -> bool:
        if self.__data_spaces is None:
            return (self.__fs.contains_in_root_storage("EncryptedPackage")
                    and self.__fs.contains_in_root_storage("EncryptionInfo"))

        # Verify data space map.
        if len(self.__data_space_map) != 1:
            return False

        entry = self.__data_space_map[0]
        if entry.DataSpaceName != "StrongEncryptionDataSpace":
            return False

        if len(entry.ReferenceComponents) != 1:
            return False

        if entry.ReferenceComponents[0] != "EncryptedPackage":
            return False

        # This is enough to detect the ECMA-376 encryption.
        return True

    def read_data_space_map(self) -> None:
        reader = BinaryReader(self.__data_spaces.fetch_stream("DataSpaceMap"))

        header_length = reader.read_int_32()
        if header_length != 0x00000008:
            raise InvalidOperationException("Unexpected header length.")

        self.__data_space_map: list[DataSpaceMapEntry] = []

        entry_count = reader.read_int_32()
        for _ in range(entry_count):
            entry = DataSpaces.read_data_space_map_entry(reader)
            self.__data_space_map.append(entry)

    @staticmethod
    def read_data_space_map_entry(reader: BinaryReader) -> DataSpaceMapEntry:
        entry = DataSpaceMapEntry()

        reader.read_int_32()  # entryLength
        component_count = reader.read_int_32()
        for _ in range(component_count):
            reader.read_int_32()  # componentType: stream or storage, not needed
            component = DataSpaces.read_unicode_lpp_4(reader)
            entry.ReferenceComponents.append(component)

        entry.DataSpaceName = DataSpaces.read_unicode_lpp_4(reader)

        return entry

    def read_transform_references(self, dataSpaceName: str) -> list[str]:
        data_space_info = self.__data_spaces.fetch_storage("DataSpaceInfo")
        reader = BinaryReader(data_space_info.fetch_stream(dataSpaceName))

        header_length = reader.read_int_32()
        if header_length != 8:
            raise InvalidOperationException("Unexpected header length.")

        transform_count = reader.read_int_32()
        result: list[str] = []
        for _ in range(transform_count):
            result.append(DataSpaces.read_unicode_lpp_4(reader))

        return result

    @staticmethod
    def read_unicode_lpp_4(reader: BinaryReader) -> str:
        length_bytes = reader.read_int_32()
        data = reader.read_bytes(length_bytes)
        streamutil.seek_to_next_page(reader.base_stream, 4)
        return Encoding.unicode.get_string(data)

    def verify_data_spaces_version(self) -> None:
        # Word does not check the Version stream.
        if self.__data_spaces.contains_key(self.__version_stream_name):
            reader = BinaryReader(self.__data_spaces.fetch_stream(self.__version_stream_name))

            if DataSpaces.read_unicode_lpp_4(reader) != "Microsoft.Container.DataSpaces":
                raise InvalidOperationException("Unexpected FeatureIdentifier.")

            DataSpaces.verify_reader_updater_writer(reader)

    def verify_ecma_376_encryption_transform(self) -> None:
        # Verify data space info.
        transform_references = self.read_transform_references("StrongEncryptionDataSpace")
        if len(transform_references) != 1 or transform_references[0] != "StrongEncryptionTransform":
            raise InvalidOperationException("Unexpected transform references.")

        transform_info = self.__data_spaces.fetch_storage("TransformInfo")
        transform_storage = transform_info.fetch_storage(transform_references[0])

        primary_stream = transform_storage.get_stream_zero_positioned("\u0006Primary")
        if primary_stream is None:
            primary_stream = transform_storage.fetch_stream("Primary")

        reader = BinaryReader(primary_stream)

        # Verify IRMDSTransformInfo
        reader.read_int_32()  # transformLength

        transform_type = reader.read_int_32()
        if transform_type != 1:
            raise InvalidOperationException("Unexpected transform type.")

        # Word does not verify the rest (ID, name and reader/updater/writer versions).
        DataSpaces.read_unicode_lpp_4(reader)  # "{FF9A3F03-56EF-4613-BDD5-5A41C1D07246}"
        DataSpaces.read_unicode_lpp_4(reader)  # "Microsoft.Container.EncryptionTransform"

        if streamutil.has_enough_bytes_to_read(reader, 4 * 3):  # 3 * Int32
            DataSpaces.verify_reader_updater_writer(reader)

        # The transform info stored here has no authority in the spec and is ignored.

    @staticmethod
    def verify_reader_updater_writer(reader: BinaryReader) -> None:
        reader_version = reader.read_int_32()
        if reader_version != 0x00000001:
            raise InvalidOperationException("Unexpected reader version.")

        updated_version = reader.read_int_32()
        if updated_version != 0x00000001:
            raise InvalidOperationException("Unexpected updated version.")

        writer_version = reader.read_int_32()
        if writer_version != 0x00000001:
            raise InvalidOperationException("Unexpected writer version.")