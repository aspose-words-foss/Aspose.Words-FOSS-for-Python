from __future__ import annotations

import typing
from typing import overload

from aspose.foundation.opcpackaging.opccontenttype import Relationships
from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
from aspose.foundation.base.stringutil import has_chars
from aspose.foundation.common.zipexception import ZipException
from aspose.foundation import _fast_paths
from aspose.foundation import _fast_package
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging import opccontenttypeswriter
    from aspose.foundation.opcpackaging import opcrelswriter
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.foundation.common.compresseddata import get_stream
    from dotnet.collections import IComparer
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import streams
    from aspose.foundation.base.fileformat import FileFormat
    from aspose.foundation.common.fileformatcore import from_ext
    from aspose.foundation.warnings.iwarningcallbackcore import IWarningCallbackCore
    from aspose.foundation.opcpackaging.opcpackagepart import OpcPackagePart
    from aspose.foundation.collections.auto.stringtostringdictionary import StringToStringDictionary
    from aspose.foundation.base.stringutil import trim_right_cr_lf_stream
    from aspose.foundation.io.tempfiler import TempFiler
    from aspose.foundation.warnings.warningsourcecore import WarningSourceCore
    from aspose.foundation.warnings.warningtypecore import WarningTypeCore
    from aspose.foundation.common.zip64option import Zip64Option
    from aspose.foundation.common.zipcompressionlevel import ZipCompressionLevel
    from aspose.foundation.common.zipreaderpal import ZipReaderPal
    from aspose.foundation.common.zipwriterpal import ZipWriterPal
else:
    opccontenttypeswriter = _lazy_import(globals(), 'opccontenttypeswriter', 'aspose.foundation.opcpackaging', 'opccontenttypeswriter')
    opcrelswriter = _lazy_import(globals(), 'opcrelswriter', 'aspose.foundation.opcpackaging', 'opcrelswriter')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    get_stream = _lazy_import(globals(), 'get_stream', 'aspose.foundation.common.compresseddata', 'get_stream')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    streams = _lazy_import(globals(), 'streams', 'dotnet.encoding', 'streams')
    FileFormat = _lazy_import(globals(), 'FileFormat', 'aspose.foundation.base.fileformat', 'FileFormat')
    from_ext = _lazy_import(globals(), 'from_ext', 'aspose.foundation.common.fileformatcore', 'from_ext')
    OpcPackagePart = _lazy_import(globals(), 'OpcPackagePart', 'aspose.foundation.opcpackaging.opcpackagepart', 'OpcPackagePart')
    StringToStringDictionary = _lazy_import(globals(), 'StringToStringDictionary', 'aspose.foundation.collections.auto.stringtostringdictionary', 'StringToStringDictionary')
    trim_right_cr_lf_stream = _lazy_import(globals(), 'trim_right_cr_lf_stream', 'aspose.foundation.base.stringutil', 'trim_right_cr_lf_stream')
    WarningSourceCore = _lazy_import(globals(), 'WarningSourceCore', 'aspose.foundation.warnings.warningsourcecore', 'WarningSourceCore')
    WarningTypeCore = _lazy_import(globals(), 'WarningTypeCore', 'aspose.foundation.warnings.warningtypecore', 'WarningTypeCore')
    ZipCompressionLevel = _lazy_import(globals(), 'ZipCompressionLevel', 'aspose.foundation.common.zipcompressionlevel', 'ZipCompressionLevel')
    ZipReaderPal = _lazy_import(globals(), 'ZipReaderPal', 'aspose.foundation.common.zipreaderpal', 'ZipReaderPal')
    ZipWriterPal = _lazy_import(globals(), 'ZipWriterPal', 'aspose.foundation.common.zipwriterpal', 'ZipWriterPal')


class OpcPackage(OpcPackageBase):
    ContentTypesPartName: str = "/[Content_Types].xml"

    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, comparer: IComparer[str], compressionLevel: ZipCompressionLevel, zip64: Zip64Option, /) -> None: ...

    @overload
    def __init__(self, filename: str, /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], skipNonTextParts: bool, warningCallback: IWarningCallbackCore, /) -> None: ...

    @overload
    def __init__(self, stream: typing.IO[bytes], skipNonTextParts: bool, warningCallback: IWarningCallbackCore, tempFiler: TempFiler, /) -> None: ...

    def __init__(self, comparer: IComparer[str] | str | typing.IO[bytes] = ..., compressionLevel: ZipCompressionLevel | bool = ..., zip64: Zip64Option | IWarningCallbackCore = ..., tempFiler: TempFiler = ..., /) -> None:
        # Only the comparer overload hands a comparer to the base constructor.
        if isinstance(compressionLevel, ZipCompressionLevel):
            super().__init__(comparer)
        else:
            super().__init__()

        # Field initializers, run by every overload that does not chain with this(...).
        self.__skip_non_text_parts: bool = False
        self.__compression_level: ZipCompressionLevel = ZipWriterPal.DefaultCompressionLevel
        self.__zip_64_option: Zip64Option = ZipWriterPal.DefaultZip64Mode
        self.__warn_callback: IWarningCallbackCore = None
        self.__temp_filer: TempFiler = None

        if isinstance(compressionLevel, ZipCompressionLevel):
            # OpcPackage(IComparer<string> comparer, ZipCompressionLevel compressionLevel, Zip64Option zip64)
            self.__compression_level = compressionLevel
            self.__zip_64_option = zip64
        elif comparer is ...:
            # OpcPackage()
            pass
        elif isinstance(comparer, str):
            # OpcPackage(string filename)
            with open(comparer, "rb") as stream:
                self.load_core(stream)
        else:
            # OpcPackage(Stream stream[, bool skipNonTextParts, IWarningCallbackCore warningCallback[, TempFiler tempFiler]])
            self.__skip_non_text_parts = False if compressionLevel is ... else compressionLevel
            self.__warn_callback = None if zip64 is ... else zip64
            self.__temp_filer = None if tempFiler is ... else tempFiler
            self.load_core(comparer)

    def assign_content_types_to_parts(self, contentTypes: StringToStringDictionary) -> None:
        for part in self.parts:
            # The part name first (an override), then the extension (a default).
            content_type = contentTypes[part.name]
            if not has_chars(content_type):
                content_type = contentTypes[part.extension]
            part.content_type = content_type

    @staticmethod
    def can_contain_text(part: OpcPackagePart) -> bool:
        file_format = from_ext(part.extension)
        return file_format not in (
            FileFormat.Bmp,
            FileFormat.Emf,
            FileFormat.Gif,
            FileFormat.Jpeg,
            FileFormat.Mov,
            FileFormat.Pict,
            FileFormat.Png,
            FileFormat.Svg,
            FileFormat.Tiff,
            FileFormat.Wmf,
            FileFormat.WebP,
            FileFormat.Odttf,
        )

    def get_part_stream(self, zipReader: ZipReaderPal, part: OpcPackagePart) -> typing.IO[bytes]:
        file_format = from_ext(part.extension)
        mb = 1 << 20

        if file_format == FileFormat.Emf and zipReader.entry_length > 1 * mb:
            # Kept compressed: the data is stored as it is, marked by its header.
            compressed_data = zipReader.load_compressed_entry_to_byte_array()
            return MemoryStream(compressed_data)

        if (
            self.__temp_filer is not None
            and self.__temp_filer.is_temp_files_enabled
            and file_format == FileFormat.Xml
            and zipReader.entry_length > 50 * mb
        ):
            stream = self.__temp_filer.get_new_stream()
            zipReader.extract_entry_to_stream(stream)
            stream.seek(0)
            return stream

        return zipReader.load_compressed_entry_to_memory()

    def load_core(self, stream: typing.IO[bytes]) -> None:
        self.load_parts(stream)
        content_types = self.read_content_types()
        self.assign_content_types_to_parts(content_types)
        self.load_relationships()

    def load_parts(self, stream: typing.IO[bytes]) -> None:
        with ZipReaderPal(stream) as zip_reader:
            while zip_reader.move_to_next_entry():
                part = OpcPackagePart(self.zip_name_to_part_name(zip_reader.entry_file_name), "")
                part.zip_entry_last_modified = zip_reader.entry_last_modified
                self.parts.add(part)

                if self.__skip_non_text_parts and not self.can_contain_text(part):
                    continue

                try:
                    part.stream = self.get_part_stream(zip_reader, part)
                except ZipException as ex:
                    # A part that cannot be read is reported to the callback, or failed in debug.
                    msg = "Unable to extract {0} part."
                    if self.__warn_callback is not None:
                        self.__warn_callback.warn(WarningTypeCore.DataLoss, WarningSourceCore.Unknown, msg, part.name)
                    else:
                        pass

        stream.seek(streams.length(stream))

    @staticmethod
    def part_name_to_zip_name(partName: str) -> str:
        return partName.lstrip("/")

    def read_content_types(self) -> StringToStringDictionary:
        if _fast_paths.ENABLED:
            result = _fast_package.read_content_types(self)
            if result is not _fast_paths.DECLINED:
                return result
        return self._read_content_types_port()

    def _read_content_types_port(self) -> StringToStringDictionary:
        # Content types are detected case insensitively.
        content_types = StringToStringDictionary(False)

        part = self.fetch_part_by_name(self.ContentTypesPartName)
        part_reader = AnyXmlReader(part.stream)
        while part_reader.read_child("Types"):
            local_name = part_reader.local_name
            if local_name == "Default":
                self.read_default_content_type(part_reader, content_types)
            elif local_name == "Override":
                self.read_override_content_type(part_reader, content_types)
            else:
                part_reader.ignore_element()

        return content_types

    @staticmethod
    def read_default_content_type(partReader: AnyXmlReader, contentTypes: StringToStringDictionary) -> None:
        if _fast_paths.ENABLED:
            if _fast_package.read_default_content_type(partReader, contentTypes) is not _fast_paths.DECLINED:
                return
        OpcPackage._read_default_content_type_port(partReader, contentTypes)

    @staticmethod
    def _read_default_content_type_port(partReader: AnyXmlReader, contentTypes: StringToStringDictionary) -> None:
        content_type = None
        extension = None

        while partReader.move_to_next_attribute():
            local_name = partReader.local_name
            if local_name == "Extension":
                extension = partReader.value
            elif local_name == "ContentType":
                content_type = partReader.value

        if has_chars(content_type) and has_chars(extension):
            contentTypes[extension] = content_type

    @staticmethod
    def read_override_content_type(partReader: AnyXmlReader, contentTypes: StringToStringDictionary) -> None:
        if _fast_paths.ENABLED:
            if _fast_package.read_override_content_type(partReader, contentTypes) is not _fast_paths.DECLINED:
                return
        OpcPackage._read_override_content_type_port(partReader, contentTypes)

    @staticmethod
    def _read_override_content_type_port(partReader: AnyXmlReader, contentTypes: StringToStringDictionary) -> None:
        content_type = None
        part_name = None

        while partReader.move_to_next_attribute():
            local_name = partReader.local_name
            if local_name == "PartName":
                part_name = partReader.value
            elif local_name == "ContentType":
                content_type = partReader.value

        if has_chars(content_type) and has_chars(part_name):
            contentTypes[part_name] = content_type

    def save(self, stream: typing.IO[bytes]) -> None:
        zip_writer = ZipWriterPal(stream, self.__compression_level, self.__zip_64_option)
        for part in self.parts:
            part.stream.seek(0)
            part_stream = get_stream(part.stream)
            zip_writer.add_entry(
                self.part_name_to_zip_name(part.name),
                trim_right_cr_lf_stream(part_stream),
                part.zip_entry_last_modified,
            )
        zip_writer.finish()

    def update_relationships_and_content_types(self) -> None:
        # Relationships and content types are rewritten, so their parts are removed first.
        parts_to_remove: list[OpcPackagePart] = []
        for part in self.parts:
            if part.content_type == Relationships or part.name == self.ContentTypesPartName:
                parts_to_remove.append(part)

        for part in parts_to_remove:
            self.parts.remove(part.name)

        opcrelswriter.write(self, False)
        opccontenttypeswriter.write(self, False)

    @staticmethod
    def zip_name_to_part_name(zipName: str) -> str:
        # Paths to parts are separated by back-slash in the zip; parts use slash.
        return "/" + zipName.replace("\\", "/")