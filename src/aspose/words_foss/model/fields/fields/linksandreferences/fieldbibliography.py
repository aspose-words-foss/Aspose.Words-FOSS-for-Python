from __future__ import annotations
import typing

from aspose.foundation.common.nullableint32 import NullableInt32
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import nullableextension
    from aspose.words_foss.model.bibliography.bibliography import Bibliography
    from aspose.words_foss.model.fields.fields.linksandreferences.bibliographyxmlbuilder import BibliographyXmlBuilder
    from dotnet.encoding import StreamReader
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliographyutils import get_current_culture_lcid
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliographyutils import get_effective_lcid
    from aspose.words_foss.model.fields.fieldcode.fieldswitchtype import FieldSwitchType
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateaction import FieldUpdateAction
    from aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage import FieldUpdateActionInsertErrorMessage
    from aspose.words_foss.model.bibliography.source import Source
else:
    nullableextension = _lazy_import(globals(), 'nullableextension', 'aspose.foundation.common', 'nullableextension')
    BibliographyXmlBuilder = _lazy_import(globals(), 'BibliographyXmlBuilder', 'aspose.words_foss.model.fields.fields.linksandreferences.bibliographyxmlbuilder', 'BibliographyXmlBuilder')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    get_current_culture_lcid = _lazy_import(globals(), 'get_current_culture_lcid', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliographyutils', 'get_current_culture_lcid')
    get_effective_lcid = _lazy_import(globals(), 'get_effective_lcid', 'aspose.words_foss.model.fields.fields.linksandreferences.fieldbibliographyutils', 'get_effective_lcid')
    FieldSwitchType = _lazy_import(globals(), 'FieldSwitchType', 'aspose.words_foss.model.fields.fieldcode.fieldswitchtype', 'FieldSwitchType')
    FieldUpdateActionInsertErrorMessage = _lazy_import(globals(), 'FieldUpdateActionInsertErrorMessage', 'aspose.words_foss.model.fields.update.fieldupdateaction.fieldupdateactioninserterrormessage', 'FieldUpdateActionInsertErrorMessage')


class FieldBibliography(Field, IFieldCodeTokenInfoProvider):
    __format_language_id_switch: str = "\\l"
    __filter_language_id_switch: str = "\\f"
    __source_tag_switch: str = "\\m"
    __missed_sources_error_message: str = "There are no sources in the current document."
    __max_source_tag_switches_count: int = 10
    __unknown_lcid: NullableInt32 = NullableInt32(-1)

    def build_bibliography_xml(self, sources: list[Source]) -> typing.IO[bytes]:
        builder = BibliographyXmlBuilder("Bibliography", self.get_effective_default_lcid())
        return builder.with_sources(sources).build_xml()

    def collect_sources(self, sources: list[Source]) -> list[Source]:
        source_tags = self.get_source_tags()
        if source_tags is not None:
            return self.collect_sources_by_tags(sources, source_tags)
        return self.collect_sources_by_filter(sources)

    def collect_sources_by_filter(self, sources: list[Source]) -> list[Source]:
        result: list[Source] = []
        filter_language_id = self.get_effective_filter_lcid()
        for source in sources:
            if self.filter_source(source, filter_language_id):
                result.append(source)
        return result

    @staticmethod
    def collect_sources_by_tags(sources: list[Source], sourceTags: list[str]) -> list[Source]:
        result: list[Source] = []
        for source_tag in sourceTags:
            source = FieldBibliography.get_first_source_by_tag(sources, source_tag)
            if source is not None:
                result.append(source)
        return result

    @property
    def filter_language_id(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__filter_language_id_switch)

    @filter_language_id.setter
    def filter_language_id(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__filter_language_id_switch, value)

    @staticmethod
    def filter_source(source: Source, languageId: NullableInt32) -> bool:
        if not languageId.has_value:
            return True
        return source.normalized_lcid == languageId.value

    @property
    def format_language_id(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__format_language_id_switch)

    @format_language_id.setter
    def format_language_id(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__format_language_id_switch, value)

    def get_default_lcid(self) -> str:
        filter_language_id = self.filter_language_id
        if filter_language_id:
            return filter_language_id
        format_language_id = self.format_language_id
        if format_language_id:
            return format_language_id
        return None

    def get_effective_default_lcid(self) -> int:
        lcid = self.get_default_lcid()
        return get_effective_lcid(lcid)

    def get_effective_filter_lcid(self) -> NullableInt32:
        if not self.field_code_cache.has_switch(self.__filter_language_id_switch):
            return NullableInt32.Null
        filter_language_id = self.filter_language_id
        if filter_language_id == "":
            return self.__unknown_lcid
        if not filter_language_id:
            return nullableextension.as_nullable(get_current_culture_lcid())
        return nullableextension.as_nullable(get_effective_lcid(filter_language_id))

    @staticmethod
    def get_first_source_by_tag(sources: list[Source], sourceTag: str) -> Source:
        for source in sources:
            if source.tag == sourceTag:
                return source
        return None

    def get_source_tags(self) -> list[str]:
        if not self.field_code_cache.has_switch(self.__source_tag_switch):
            return None
        source_tags = self.field_code_cache.get_switch_arguments_as_strings(self.__source_tag_switch)
        if len(source_tags) <= self.__max_source_tag_switches_count:
            return source_tags
        top10_source_tags: list[str] = [None] * self.__max_source_tag_switches_count
        for i in range(len(top10_source_tags)):
            top10_source_tags[i] = source_tags[i]
        return top10_source_tags

    def get_switch_type(self, switchName: str) -> FieldSwitchType:
        if switchName in (
            self.__format_language_id_switch,
            self.__filter_language_id_switch,
            self.__source_tag_switch,
        ):
            return FieldSwitchType.HasArgument
        return FieldSwitchType.Unknown

    @property
    def source_tag(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__source_tag_switch)

    @source_tag.setter
    def source_tag(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__source_tag_switch, value)

    @staticmethod
    def transform_bibliography_xml(xml: typing.IO[bytes], bibliography: Bibliography) -> str:
        result = bibliography.transform(xml)
        if result is None:
            return None
        with result:
            with StreamReader(result) as reader:
                return reader.read_to_end()

    def update_core(self) -> FieldUpdateAction:
        document = self.fetch_document()
        bibliography = document.bibliography

        if not bibliography.ensure_transform():
            return None

        if len(bibliography.sources) == 0:
            return FieldUpdateActionInsertErrorMessage(self, self.__missed_sources_error_message)

        sources = self.collect_sources(bibliography.sources)
        if len(sources) == 0:
            return FieldUpdateActionInsertErrorMessage(self, self.__missed_sources_error_message)

        xml = self.build_bibliography_xml(sources)
        if xml is None:
            return FieldUpdateActionInsertErrorMessage(self, self.__missed_sources_error_message)
        with xml:
            # FOSS This is the case where HTML has to be processed.
            raise NotSupportedException("FOSS")