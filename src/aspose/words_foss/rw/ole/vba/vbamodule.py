from __future__ import annotations

import copy
from typing import TYPE_CHECKING, overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.filesystem import FileSystem
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.exceptions import ArgumentException
    from aspose.words_foss.rw.ole.rlecompressor.rlecompressor import RleCompressor
    from aspose.words_foss.rw.ole.vba import vbarecord
    from aspose.words_foss.rw.ole.vba.vbamoduletype import VbaModuleType
    from aspose.words_foss.rw.ole.vba.vbarecordreader import VbaRecordReader
    from aspose.words_foss.rw.ole.vba.vbarecordwriter import VbaRecordWriter
else:
    FileSystem = _lazy_import(globals(), 'FileSystem', 'aspose.foundation.ss.filesystem', 'FileSystem')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    RleCompressor = _lazy_import(globals(), 'RleCompressor', 'aspose.words_foss.rw.ole.rlecompressor.rlecompressor', 'RleCompressor')
    vbarecord = _lazy_import(globals(), 'vbarecord', 'aspose.words_foss.rw.ole.vba', 'vbarecord')
    VbaModuleType = _lazy_import(globals(), 'VbaModuleType', 'aspose.words_foss.rw.ole.vba.vbamoduletype', 'VbaModuleType')

if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.vba.vbaproject import VbaProject


class VbaModule:
    @overload
    def __init__(self) -> None: ...

    @overload
    def __init__(self, name: str, /) -> None: ...

    def __init__(self, name: str = ..., /) -> None:
        self.__name = None
        self.__source_code = None
        self.__doc_string = None
        self.__help_context = 0
        self.__type = VbaModuleType(0)
        self.__form_memory_storage = None
        self.__project = None
        if name is not Ellipsis:
            self.__name = name
            self.__doc_string = ""
            self.__type = VbaModuleType.ProceduralModule

    def clone(self) -> VbaModule:
        lhs = copy.copy(self)

        # Set the parent project as null, it will be specified once module added to the project.
        lhs.project = None
        if self.__form_memory_storage is not None:
            try:
                # Clone memory storage using temporary memory stream.
                fs = FileSystem(self.__form_memory_storage)
                ms = MemoryStream()
                fs.save(ms)

                ms.position = 0
                fs = FileSystem(ms)
                lhs.__form_memory_storage = fs.root
            except Exception:
                return lhs

        return lhs

    @property
    def doc_string(self) -> str:
        return self.__doc_string

    @doc_string.setter
    def doc_string(self, value: str) -> None:
        self.__doc_string = value

    def extract_module_type(self, stream: MemoryStream, encoding: Encoding) -> None:
        string_proj = encoding.get_string(stream.to_array())

        all_types = VbaModule.get_all_types_of_vba_module()

        for module_type in all_types:
            name_text = "" if self.__name is None else self.__name
            search_string = VbaModule.module_type_to_string(module_type) + "=" + name_text
            if search_string in string_proj:
                self.__type = module_type

    def extract_source_code(self, moduleStream: MemoryStream, offset: int, encoding: Encoding) -> None:
        moduleStream.position = offset

        decompressed_code = MemoryStream()
        RleCompressor.decompress(moduleStream, decompressed_code)

        self.__source_code = encoding.get_string(decompressed_code.to_array())

    @property
    def form_memory_storage(self) -> MemoryStorage:
        return self.__form_memory_storage

    @staticmethod
    def get_all_types_of_vba_module() -> list[VbaModuleType]:
        return [
            VbaModuleType.DocumentModule,
            VbaModuleType.ProceduralModule,
            VbaModuleType.ClassModule,
            VbaModuleType.DesignerModule,
        ]

    @property
    def help_context(self) -> int:
        return self.__help_context

    @help_context.setter
    def help_context(self, value: int) -> None:
        self.__help_context = value

    @staticmethod
    def module_type_to_string(type: VbaModuleType) -> str:
        if type == VbaModuleType.DocumentModule:
            type_string = "Document"
        elif type == VbaModuleType.ProceduralModule:
            type_string = "Module"
        elif type == VbaModuleType.ClassModule:
            type_string = "Class"
        elif type == VbaModuleType.DesignerModule:
            type_string = "BaseClass"
        else:
            raise ArgumentException("Unknown module type")

        return type_string

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value
        if self.__project is not None:
            self.__project.mark_modified()

    @property
    def project(self) -> "VbaProject":
        return self.__project

    @project.setter
    def project(self, value: "VbaProject") -> None:
        self.__project = value

    @staticmethod
    def read(reader: VbaRecordReader, storage: MemoryStorage) -> VbaModule:
        module = VbaModule()

        try:
            module.name = reader.read_string_records(vbarecord.ModuleName, vbarecord.ModuleNameUnicode)
            stream_name = reader.read_string_records(vbarecord.StreamName, vbarecord.StreamNameUnicode)
            module.doc_string = reader.read_string_records(vbarecord.DocString, vbarecord.DocStringUnicode)

            offset = reader.read_int_32_record(vbarecord.Offset)
            module.help_context = reader.read_int_32_record(vbarecord.ModuleHelpContext)

            # CookieRecord - MUST be ignored on read. MUST be 0xFFFF on write
            reader.read_int_16_record(vbarecord.ModuleCookieRecordId)

            while True:
                # There are can be TypeRecord, ReadOnlyRecord or PrivateRecord.
                # Ignore it for a while and look for Terminator record.
                record_id = reader.read_u_int_16()
                reader.read_int_32()  # Reserved. MUST be 0x00000000. MUST be ignored.

                if record_id == vbarecord.Terminator:
                    break

            module.extract_source_code(
                storage.fetch_storage(vbarecord.VbaStorageName).fetch_stream(stream_name),
                offset,
                reader.encoding,
            )
            module.extract_module_type(storage.fetch_stream(vbarecord.ProjectStreamName), reader.encoding)

            # Save additional (currently unparsed) data if exists.
            module.__form_memory_storage = storage.get_storage_safe(module.name)

            return module
        except Exception:
            return None

    @property
    def source_code(self) -> str:
        return self.__source_code

    @source_code.setter
    def source_code(self, value: str) -> None:
        self.__source_code = value
        if self.__project is not None:
            self.__project.mark_modified()

    @property
    def type_(self) -> VbaModuleType:
        return self.__type

    @type_.setter
    def type_(self, value: VbaModuleType) -> None:
        self.__type = value

    def write(self, writer: VbaRecordWriter) -> None:
        writer.write_string_record(vbarecord.ModuleName, self.__name)
        writer.write_string_record(vbarecord.ModuleNameUnicode, Encoding.unicode, self.__name)

        writer.write_string_record(vbarecord.StreamName, self.__name)
        writer.write_string_record(vbarecord.StreamNameUnicode, Encoding.unicode, self.__name)

        writer.write_string_record(vbarecord.DocString, self.__doc_string)
        writer.write_string_record(vbarecord.DocStringUnicode, Encoding.unicode, self.__doc_string)

        writer.write_int_32_record(vbarecord.Offset, 0)
        writer.write_int_32_record(vbarecord.ModuleHelpContext, self.__help_context)

        # CookieRecord - MUST be ignored on read. MUST be 0xFFFF on write
        writer.write_u_int_16(vbarecord.ModuleCookieRecordId)
        # Write size of ushort.
        writer.write_int_32(2)
        writer.write_u_int_16(vbarecord.CookieRecord)

        module_type = (
            vbarecord.ProceduralModule
            if self.__type == VbaModuleType.ProceduralModule
            else vbarecord.NonProceduralModule
        )
        writer.write_u_int_16(module_type)
        writer.write_int_32(0)

        writer.write_u_int_16(vbarecord.Terminator)
        writer.write_int_32(0)

    type = type_


from inspect import getattr_static as _static

VbaModule.__init__ = _api.keywords(_static(VbaModule, '__init__'), False, [[], ['name']])
