from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.ole.vba import vbarecord
    from aspose.foundation.base import stringutil
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryWriter
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.rw.ole.rlecompressor.rlecompressor import RleCompressor
    from aspose.words_foss.rw.ole.vba.vbamodule import VbaModule
    from aspose.words_foss.rw.ole.vba.vbarecordwriter import VbaRecordWriter
else:
    vbarecord = _lazy_import(globals(), 'vbarecord', 'aspose.words_foss.rw.ole.vba', 'vbarecord')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    MemoryStorage = _lazy_import(globals(), 'MemoryStorage', 'aspose.foundation.ss.memorystorage', 'MemoryStorage')
    BinaryWriter = _lazy_import(globals(), 'BinaryWriter', 'dotnet.encoding', 'BinaryWriter')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    RleCompressor = _lazy_import(globals(), 'RleCompressor', 'aspose.words_foss.rw.ole.rlecompressor.rlecompressor', 'RleCompressor')
    VbaModule = _lazy_import(globals(), 'VbaModule', 'aspose.words_foss.rw.ole.vba.vbamodule', 'VbaModule')
    VbaRecordWriter = _lazy_import(globals(), 'VbaRecordWriter', 'aspose.words_foss.rw.ole.vba.vbarecordwriter', 'VbaRecordWriter')


class VbaProject_partial_part_1:
    @property
    def constants(self) -> str:
        return self._VbaProject__constants

    @property
    def description(self) -> str:
        return self._VbaProject__description

    @property
    def help_context(self) -> int:
        return self._VbaProject__help_context

    @property
    def help_file_path_1(self) -> str:
        return self._VbaProject__help_file_path_1

    @property
    def help_file_path_2(self) -> str:
        return self._VbaProject__help_file_path_2

    @property
    def lcid(self) -> int:
        return self._VbaProject__lcid

    @property
    def lcid_invoke(self) -> int:
        return self._VbaProject__lcid_invoke

    @property
    def storage(self) -> MemoryStorage:
        # While not modified return original VBA storage.
        if self._VbaProject__vba_storage is not None:
            return self._VbaProject__vba_storage

        self._VbaProject__vba_storage = MemoryStorage()

        self._VbaProject__vba_storage.add(vbarecord.VbaStorageName, MemoryStorage())
        self._VbaProject__vba_storage.add(vbarecord.ProjectStreamName, self.stream_project())

        vba_storage = self._VbaProject__vba_storage.fetch_storage(vbarecord.VbaStorageName)

        dir_ = MemoryStream()
        self.write_dir(dir_)
        dir_.seek(0)
        vba_storage.add(vbarecord.DirStreamName, dir_)

        vba_storage.add(vbarecord.CacheStreamName, self.stream_vba_project())

        # Write module source code streams.
        for module in self.modules:
            # Add designer form data to VBA project.
            if module.form_memory_storage is not None:
                self._VbaProject__vba_storage.add(module.name, module.form_memory_storage)

            new_module_stream = MemoryStream()
            if stringutil.has_chars(module.source_code):
                input_stream = MemoryStream(
                    Encoding.get_encoding(self._VbaProject__code_page).get_bytes(module.source_code))
            else:
                input_stream = MemoryStream()
            RleCompressor.compress(input_stream, new_module_stream)

            vba_storage.add(module.name, new_module_stream)

        return self._VbaProject__vba_storage

    def stream_project(self) -> MemoryStream:
        # This list of properties makes the output document readable for MSW.
        # This list is just a part of all properties, feel free to add properties.

        string_proj = StringBuilder()
        self.write_param(string_proj, vbarecord.Id, self._VbaProject__id, True)

        for module in self.modules:
            self.write_param(string_proj, VbaModule.module_type_to_string(module.type_), module.name, False)

        self.write_param(string_proj, "Name", self._VbaProject__name, True)
        self.write_param(string_proj, "VersionCompatible32", "393222000", True)

        self.write_param(string_proj, vbarecord.ProtectionState, self._VbaProject__protection_state, True)
        self.write_param(string_proj, vbarecord.Password, self._VbaProject__password, True)
        self.write_param(string_proj, vbarecord.VisibilityState, self._VbaProject__visibility_state, True)

        data = Encoding.get_encoding(self._VbaProject__code_page).get_bytes(string_proj.to_string())
        return MemoryStream(data)

    @staticmethod
    def stream_vba_project() -> MemoryStream:
        new_cache_stream = MemoryStream()
        new_cache_stream.write_byte(0xcc)
        new_cache_stream.write_byte(0x61)
        new_cache_stream.write_byte(0xff)
        new_cache_stream.write_byte(0xff)
        new_cache_stream.write_byte(0x00)
        new_cache_stream.write_byte(0x00)
        new_cache_stream.write_byte(0x00)
        return new_cache_stream

    @property
    def sys_kind(self) -> int:
        return self._VbaProject__sys_kind

    @property
    def version_major(self) -> int:
        return self._VbaProject__version_major

    @property
    def version_minor(self) -> int:
        return self._VbaProject__version_minor

    def write_dir(self, compressedDir: MemoryStream) -> None:
        dir_ = MemoryStream()
        writer = VbaRecordWriter(BinaryWriter(dir_), Encoding.get_encoding(self._VbaProject__code_page))

        # PROJECTINFORMATION
        writer.write_int_32_record(vbarecord.SysKind, self._VbaProject__sys_kind)  # PROJECTSYSKIND
        writer.write_int_32_record(vbarecord.Lcid, self._VbaProject__lcid)  # PROJECTLCID
        writer.write_int_32_record(vbarecord.LcidInvoke, self._VbaProject__lcid_invoke)  # PROJECTLCIDINVOKE
        writer.write_int_16_record(vbarecord.CodePage, self._VbaProject__code_page)  # PROJECTCODEPAGE

        writer.write_string_record(vbarecord.Name, self._VbaProject__name)

        # PROJECTDOCSTRING
        writer.write_string_record(vbarecord.Description, self._VbaProject__description)
        writer.write_string_record(vbarecord.DescriptionUnicode, Encoding.unicode, self._VbaProject__description)

        # <PROJECTHELPFILEPATH> must be defined in PROJECT Stream, if SizeOfHelpFile1 > 0.
        writer.write_string_record(vbarecord.HelpFilePath1, self._VbaProject__help_file_path_1)

        # According to specs: size of mHelpFilePath2 must be equal to size of SizeOfHelpFile1.
        # TODO check MSW behavior for the case, when sizes are not equal.
        writer.write_string_record(vbarecord.HelpFilePath2, self._VbaProject__help_file_path_2)

        writer.write_int_32_record(vbarecord.ProjectHelpContext, self._VbaProject__help_context)
        writer.write_int_32_record(vbarecord.LibFlags, 0)

        # PROJECTVERSION
        writer.write_u_int_16(vbarecord.ProjectVersion)
        # Write size of int32.
        writer.write_int_32(4)
        writer.write_u_int_32(self._VbaProject__version_major)
        writer.write_u_int_16(self._VbaProject__version_minor)

        # PROJECTCONSTANTS
        writer.write_string_record(vbarecord.Constants, self._VbaProject__constants)
        writer.write_string_record(vbarecord.ConstantsUnicode, Encoding.unicode, self._VbaProject__constants)

        # PROJECTREFERENCES
        for reference in self.references:
            reference.write(writer)

        modules_count = ((self.modules.count + 2**15) & 0xFFFF) - 2**15
        writer.write_int_16_record(vbarecord.ModulesCount, modules_count)

        # PROJECTCOOKIE
        writer.write_u_int_16(vbarecord.ProjectCookieRecordId)
        # Write size of ushort.
        writer.write_int_32(2)
        writer.write_u_int_16(vbarecord.CookieRecord)

        # Array of Module record.
        for module in self.modules:
            module.write(writer)

        # The end of dir stream
        writer.write_u_int_16(vbarecord.DirTerminator)
        writer.write_int_32(0)

        dir_.seek(0)
        RleCompressor.compress(dir_, compressedDir)

    @staticmethod
    def write_param(sb: StringBuilder, paramName: str, paramValue: str, useQuotes: bool) -> None:
        if not stringutil.has_chars(paramValue):
            return

        sb.append(paramName)
        sb.append('=')
        if useQuotes:
            sb.append('"')
        sb.append(paramValue)
        if useQuotes:
            sb.append('"')
        sb.append("\r\n")