from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.io.bigendianbinaryreader import BigEndianBinaryReader
    from aspose.foundation.fonts.truetype.cmap import Cmap
    from dotnet.exceptions import InvalidOperationException
    from aspose.foundation.fonts.truetype.namestring import NameString
    from aspose.foundation.fonts.truetype.ttfontnamerecord import TTFontNameRecord
else:
    Cmap = _lazy_import(globals(), 'Cmap', 'aspose.foundation.fonts.truetype.cmap', 'Cmap')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NameString = _lazy_import(globals(), 'NameString', 'aspose.foundation.fonts.truetype.namestring', 'NameString')
    TTFontNameRecord = _lazy_import(globals(), 'TTFontNameRecord', 'aspose.foundation.fonts.truetype.ttfontnamerecord', 'TTFontNameRecord')


class TTFontNames:
    def __init__(self) -> None:
        self.__family_names_all_languages: list[str] = None
        self.__full_font_names_all_languages: list[str] = None
        self.__font_specific_names: list[TTFontNameRecord] = None
        self.__family_name: str = None
        self.__sub_family_name: str = None
        self.__full_font_name: str = None
        self.__post_script_name: str = None
        self.__version_string: str = None

    @property
    def family_name(self) -> str:
        return self.__family_name

    @family_name.setter
    def family_name(self, value: str) -> None:
        self.__family_name = value

    @property
    def family_names_all_languages(self) -> list[str]:
        return self.__family_names_all_languages

    @staticmethod
    def filter_partially_supported_encodings(names: list[TTFontNameRecord]) -> list[TTFontNameRecord]:
        result: list[TTFontNameRecord] = []
        for rec in names:
            if TTFontNames.is_encoding_fully_supported(rec.platform_id, rec.encoding_id):
                result.append(rec)

        return result

    @property
    def font_specific_names(self) -> list[TTFontNameRecord]:
        return self.__font_specific_names

    @property
    def full_font_name(self) -> str:
        return self.__full_font_name

    @full_font_name.setter
    def full_font_name(self, value: str) -> None:
        self.__full_font_name = value

    @property
    def full_font_names_all_languages(self) -> list[str]:
        return self.__full_font_names_all_languages

    def get_font_specific_name(self, nameId: int) -> str:
        if len(self.__font_specific_names) == 0 or not TTFontNameRecord.is_font_specific_name_id(nameId):
            return None

        record = self.select_font_specific_record(
            nameId,
            Cmap.PlatformIdMicrosoft,
            Cmap.MicrosoftLanguageIdEnglishUs)
        if record is not None:
            return record.name

        record = self.select_font_specific_record(
            nameId,
            Cmap.PlatformIdMacintosh,
            Cmap.MacintoshLanguageIdEnglish)
        if record is not None:
            return record.name

        record = self.select_font_specific_record(nameId)
        return record.name if record is not None else None

    @staticmethod
    def get_name_specific_language(names: list[TTFontNameRecord], language: int) -> str:
        for rec in names:
            if rec.language_id == language:
                return rec.name

        return None

    @staticmethod
    def get_platform_names(names: list[TTFontNameRecord], platform: int) -> list[str]:
        result: list[str] = []
        for record in names:
            if record.platform_id == platform:
                result.append(record.name)

        return result

    @staticmethod
    def is_encoding_fully_supported(platform: int, encoding: int) -> bool:
        # Currently only MS PRC encoding may return unreliable result. Other encoding are properly supported.
        return not (platform == Cmap.PlatformIdMicrosoft and encoding == Cmap.MicrosoftEncodingIdPrc)

    @property
    def post_script_name(self) -> str:
        return self.__post_script_name

    @post_script_name.setter
    def post_script_name(self, value: str) -> None:
        self.__post_script_name = value

    @staticmethod
    def read(reader: BigEndianBinaryReader) -> TTFontNames:
        table_start = reader.base_stream.tell()
        format_ = reader.read_u_int_16()
        if format_ != 0:
            raise InvalidOperationException("Unsupported Name table format.")

        count = reader.read_u_int_16()
        # Offset to start of string storage (from start of table).
        string_storage_offset = reader.read_u_int_16()

        # Read NameRecords.
        result = TTFontNames()
        family_names: list[TTFontNameRecord] = []
        subfamily_names: list[TTFontNameRecord] = []
        full_names: list[TTFontNameRecord] = []
        post_script_names: list[TTFontNameRecord] = []
        versions: list[TTFontNameRecord] = []
        result.__font_specific_names = []

        for _ in range(count):
            record = TTFontNameRecord.read(reader, table_start, string_storage_offset)
            if record is None:
                continue

            name_id = record.name_id
            if name_id == NameString.FamilyName:
                family_names.append(record)
            elif name_id == NameString.SubFamilyName:
                subfamily_names.append(record)
            elif name_id == NameString.FullFontName:
                full_names.append(record)
            elif name_id == NameString.PostSciptName:
                post_script_names.append(record)
            elif name_id == NameString.Version:
                versions.append(record)

            if record.is_font_specific_name:
                result.__font_specific_names.append(record)

        result.family_name = TTFontNames.select_single_name(family_names)
        result.sub_family_name = TTFontNames.select_single_name(subfamily_names)
        result.full_font_name = TTFontNames.select_single_name(full_names)
        result.post_script_name = TTFontNames.select_single_name(post_script_names)
        result.version_string = TTFontNames.select_single_name(versions)
        result.__family_names_all_languages = TTFontNames.select_names_list(family_names)
        result.__full_font_names_all_languages = TTFontNames.select_names_list(full_names)

        if result.family_name is None or result.sub_family_name is None or result.full_font_name is None:
            raise InvalidOperationException("Font do not have required names.")

        return result

    @overload
    def select_font_specific_record(self, nameId: int, platform: int, language: int, /) -> TTFontNameRecord: ...
    @overload
    def select_font_specific_record(self, nameId: int, /) -> TTFontNameRecord: ...
    def select_font_specific_record(self, nameId: int, platform: int = ..., language: int = ..., /) -> TTFontNameRecord:
        if platform is ... or language is ...:
            for record in self.font_specific_names:
                if int(record.name_id) == nameId:
                    return record
            return None

        for record in self.font_specific_names:
            if int(record.name_id) == nameId and record.platform_id == platform and record.language_id == language:
                return record
        return None

    @staticmethod
    def select_names_list(names: list[TTFontNameRecord]) -> list[str]:
        # WORDSNET-10040 Experiments shows that MW prefers Windows platform and ignores other platform entries if it is available.
        # Follow the MW logic and use only single platform names in following order: MS, Mac, Unicode.
        result = TTFontNames.get_platform_names(names, Cmap.PlatformIdMicrosoft)
        if len(result) == 0:
            result = TTFontNames.get_platform_names(names, Cmap.PlatformIdMacintosh)
        if len(result) == 0:
            result = TTFontNames.get_platform_names(names, Cmap.PlatformIdUnicode)

        return result

    @staticmethod
    def select_single_name(names: list[TTFontNameRecord]) -> str:
        # First priority is platform: MS->Mac->Unicode.
        result = TTFontNames.select_single_name_platform(names, Cmap.PlatformIdMicrosoft)
        if result is None:
            result = TTFontNames.select_single_name_platform(names, Cmap.PlatformIdMacintosh)
        if result is None:
            result = TTFontNames.select_single_name_platform(names, Cmap.PlatformIdUnicode)
        return result

    @staticmethod
    def select_single_name_language(names: list[TTFontNameRecord], platform: int) -> str:
        if len(names) == 0:
            return None

        # Third priority is language. First try to get English name.
        result: str = None
        if platform == Cmap.PlatformIdMicrosoft:
            result = TTFontNames.get_name_specific_language(names, Cmap.MicrosoftLanguageIdEnglishUs)
        elif platform == Cmap.PlatformIdMacintosh:
            result = TTFontNames.get_name_specific_language(names, Cmap.MacintoshLanguageIdEnglish)

        # If there are no English name then use any name.
        if result is None:
            result = names[0].name

        return result

    @staticmethod
    def select_single_name_platform(names: list[TTFontNameRecord], platform: int) -> str:
        platform_name = TTFontNames.get_platform_names(names, platform)
        if len(platform_name) == 0:
            return None

        # Second priority is encoding. First try filer partially supported encodings.
        filtered_names = TTFontNames.filter_partially_supported_encodings(names)

        # If there are no fully supported encoding, use all other.
        if len(filtered_names) == 0:
            filtered_names = names

        return TTFontNames.select_single_name_language(filtered_names, platform)

    @property
    def sub_family_name(self) -> str:
        return self.__sub_family_name

    @sub_family_name.setter
    def sub_family_name(self, value: str) -> None:
        self.__sub_family_name = value

    @property
    def version_string(self) -> str:
        return self.__version_string

    @version_string.setter
    def version_string(self, value: str) -> None:
        self.__version_string = value