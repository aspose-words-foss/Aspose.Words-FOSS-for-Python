from __future__ import annotations
import copy
import re
from typing import overload

from aspose.words_foss.rw.ole.vba.vbaproject_partial_part_1 import VbaProject_partial_part_1
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.ss.memorystorage import MemoryStorage
    from dotnet.encoding import BinaryReader
    from dotnet.encoding import Encoding
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.ole.rlecompressor.rlecompressor import RleCompressor
    from aspose.words_foss.rw.ole.vba.vbamodule import VbaModule
    from aspose.words_foss.rw.ole.vba.vbamodulecollection import VbaModuleCollection
    from aspose.words_foss.rw.ole.vba.vbamoduletype import VbaModuleType
    from aspose.words_foss.rw.ole.vba.vbarecordreader import VbaRecordReader
    from aspose.words_foss.rw.ole.vba.vbareference import VbaReference
    from aspose.words_foss.rw.ole.vba import vbarecord
else:
    BinaryReader = _lazy_import(globals(), 'BinaryReader', 'dotnet.encoding', 'BinaryReader')
    Encoding = _lazy_import(globals(), 'Encoding', 'dotnet.encoding', 'Encoding')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    RleCompressor = _lazy_import(globals(), 'RleCompressor', 'aspose.words_foss.rw.ole.rlecompressor.rlecompressor', 'RleCompressor')
    VbaModule = _lazy_import(globals(), 'VbaModule', 'aspose.words_foss.rw.ole.vba.vbamodule', 'VbaModule')
    VbaModuleCollection = _lazy_import(globals(), 'VbaModuleCollection', 'aspose.words_foss.rw.ole.vba.vbamodulecollection', 'VbaModuleCollection')
    VbaModuleType = _lazy_import(globals(), 'VbaModuleType', 'aspose.words_foss.rw.ole.vba.vbamoduletype', 'VbaModuleType')
    VbaRecordReader = _lazy_import(globals(), 'VbaRecordReader', 'aspose.words_foss.rw.ole.vba.vbarecordreader', 'VbaRecordReader')
    VbaReference = _lazy_import(globals(), 'VbaReference', 'aspose.words_foss.rw.ole.vba.vbareference', 'VbaReference')
    vbarecord = _lazy_import(globals(), 'vbarecord', 'aspose.words_foss.rw.ole.vba', 'vbarecord')


class VbaProject(VbaProject_partial_part_1):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, vbaStorage: MemoryStorage, /) -> None: ...
    def __init__(self, vbaStorage: MemoryStorage = ..., /) -> None:
        self.__reader = None
        self.__code_page = 0
        self.__name = None
        self.__modules_collection = None
        self.__references = None
        self.__sys_kind = 0
        self.__lcid = 0
        self.__lcid_invoke = 0
        self.__description = None
        self.__help_file_path_1 = None
        self.__help_file_path_2 = None
        self.__help_context = 0
        self.__lib_flags = 0
        self.__version_major = 0
        self.__version_minor = 0
        self.__constants = None
        self.__vba_storage = None
        self.__signature = None
        self.__macro_names = None
        self.__protection_state = None
        self.__password = None
        self.__visibility_state = None
        self.__id = None
        if vbaStorage is ...:
            self.__name = "Project"
            self.__sys_kind = 1
            self.__code_page = 1251
            self.__lcid = 0x00000409
            self.__lcid_invoke = 0x00000409
            self.__version_major = 1
            self.__version_minor = 1
            self.__description = ""
            self.__vba_storage = None

            module = VbaModule("ThisDocument")
            module.type_ = VbaModuleType.DocumentModule
            self.modules.add(module)
        else:
            self.__vba_storage = vbaStorage
            try:
                compressed_dir = vbaStorage.fetch_storage(vbarecord.VbaStorageName).fetch_stream(vbarecord.DirStreamName)
                dir_stream = MemoryStream()

                RleCompressor.decompress(compressed_dir, dir_stream)
                dir_stream.position = 0

                self.__reader = VbaRecordReader(BinaryReader(dir_stream))

                # PROJECTINFORMATION
                self.__sys_kind = self.__reader.read_int_32_record(vbarecord.SysKind)
                self.__lcid = self.__reader.read_int_32_record(vbarecord.Lcid)
                self.__lcid_invoke = self.__reader.read_int_32_record(vbarecord.LcidInvoke)
                self.__code_page = self.__reader.read_int_16_record(vbarecord.CodePage)
                self.__reader.encoding = Encoding.get_encoding(self.__code_page)

                self.__name = self.__reader.read_string_record(vbarecord.Name)

                # PROJECTDOCSTRING
                self.__description = self.__reader.read_string_records(vbarecord.Description, vbarecord.DescriptionUnicode)
                # <PROJECTHELPFILEPATH> must be defined in PROJECT Stream, if SizeOfHelpFile1 > 0.
                self.__help_file_path_1 = self.__reader.read_string_record(vbarecord.HelpFilePath1)

                # [MS-OVBA] 2009 was using ID 0x49 (VbaRecord.HelpFilePath2Obsolete).
                # [MS-OVBA] 2019 is using ID 0x3d (VbaRecord.HelpFilePath2).
                # Let's make optional read here to be able to import old documents as well.
                if self.__reader.peek_id() == vbarecord.HelpFilePath2Obsolete:
                    self.__help_file_path_2 = self.__reader.read_string_record(vbarecord.HelpFilePath2Obsolete)
                else:
                    self.__help_file_path_2 = self.__reader.read_string_record(vbarecord.HelpFilePath2)

                self.__help_context = self.__reader.read_int_32_record(vbarecord.ProjectHelpContext)
                self.__lib_flags = self.__reader.read_int_32_record(vbarecord.LibFlags)

                # PROJECTVERSION
                self.__reader.read_version_record(vbarecord.ProjectVersion)
                self.__version_major = self.__reader.read_u_int_32()
                self.__version_minor = self.__reader.read_u_int_16()

                # PROJECTCONSTANTS
                if self.__reader.peek_id() == vbarecord.Constants:
                    self.__constants = self.__reader.read_string_records(vbarecord.Constants, vbarecord.ConstantsUnicode)

                # PROJECTREFERENCES
                while True:
                    if self.__reader.peek_id() == vbarecord.ModulesCount:
                        # Start of PROJECTMODULES
                        break

                    self.references.add(VbaReference.read(self.__reader))

                modules_count = self.__reader.read_int_16_record(vbarecord.ModulesCount)
                self.__reader.read_bytes(8)  # PROJECTCOOKIE

                # Array of Module record.
                for _ in range(modules_count):
                    module = VbaModule.read(self.__reader, vbaStorage)
                    if module is not None:
                        self.modules.add_internal(module)

                self.parse_project_stream()
            except Exception:
                pass

    def add_macro_name(self, macroName: str) -> None:
        if self.__macro_names is None:
            self.__macro_names = []

        self.__macro_names.append(macroName)

    def clone(self) -> 'VbaProject':
        lhs = copy.copy(self)

        lhs.__modules_collection = self.__modules_collection.clone(lhs)
        lhs.__references = self.references.clone()

        if self.__macro_names is not None:
            lhs.__macro_names = []
            for macro_name in self.__macro_names:
                lhs.add_macro_name(macro_name)

        return lhs

    @property
    def code_page(self) -> int:
        return self.__code_page

    @code_page.setter
    def code_page(self, value: int) -> None:
        # (short)value: narrowing cast keeps the low 16 bits
        self.__code_page = ((value + 0x8000) & 0xFFFF) - 0x8000

    @staticmethod
    def get_param_value_by_name(stringProj: str, paramName: str) -> str:
        # Concat '="' to avoid finding paramName in other places.
        param = paramName + '="'

        i = stringProj.find(param)
        if i == -1:
            return ""

        first = stringProj.find('"', i) + 1

        last = stringProj.find('"', first)

        if first > 0 and last > 0:
            return stringProj[first:last]

        return ""

    @property
    def is_protected(self) -> bool:
        return self.__id == "{00000000-0000-0000-0000-000000000000}"

    @property
    def is_signed(self) -> bool:
        return self.__signature is not None

    @property
    def lib_flags(self) -> int:
        return self.__lib_flags

    @property
    def macro_names(self) -> list[str]:
        return self.__macro_names

    @macro_names.setter
    def macro_names(self, value: list[str]) -> None:
        self.__macro_names = value

    def mark_modified(self) -> None:
        self.__vba_storage = None
        self.__signature = None

        self.rebuild_macro_names()

    @property
    def modules(self) -> VbaModuleCollection:
        if self.__modules_collection is None:
            self.__modules_collection = VbaModuleCollection(self)
        return self.__modules_collection

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        self.__name = value
        self.mark_modified()

    def parse_project_stream(self) -> None:
        stream = self.__vba_storage.fetch_stream(vbarecord.ProjectStreamName)

        string_proj = self.__reader.encoding.get_string(stream.to_array())

        self.__id = self.get_param_value_by_name(string_proj, vbarecord.Id)
        self.__protection_state = self.get_param_value_by_name(string_proj, vbarecord.ProtectionState)
        self.__password = self.get_param_value_by_name(string_proj, vbarecord.Password)
        self.__visibility_state = self.get_param_value_by_name(string_proj, vbarecord.VisibilityState)

    def rebuild_macro_names(self) -> None:
        if self.__macro_names is not None:
            self.__macro_names.clear()

        for module in self.modules:
            if module.source_code:
                # Do naive scan for subroutines names.
                for line in module.source_code.split("\r\n"):
                    match = re.search(r"Sub\s*([a-z, A-Z, 0-9]*)\(\)", line)

                    if match is not None:
                        project_name = '' if self.name is None else self.name
                        module_name = '' if module.name is None else module.name
                        self.add_macro_name(f"{project_name}.{module_name}.{match.group(1)}")

    @property
    def references(self) -> 'VbaReferenceCollection':
        from aspose.words_foss.rw.ole.vba.vbareferencecollection import VbaReferenceCollection

        if self.__references is None:
            self.__references = VbaReferenceCollection(self)

        return self.__references

    @property
    def signature(self) -> list[int]:
        return self.__signature

    @signature.setter
    def signature(self, value: list[int]) -> None:
        self.__signature = value


from inspect import getattr_static as _static

VbaProject.__init__ = _api.keywords(_static(VbaProject, '__init__'), False, [[], ['vbaStorage']])
