from __future__ import annotations

import typing
from typing import overload

from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
from aspose.foundation.xml.anyxmlreader import AnyXmlReader
from aspose.foundation.xml.ianyxmlbuilder import IAnyXmlBuilder
from aspose.words_foss.model.bibliography.bibliography import Bibliography
from dotnet.collections import KeyValuePair
from dotnet.encoding import MemoryStream
from dotnet.globalization import NumberParsing, NumberStyles
from aspose.words_foss.resourceutil import fetch_resource_stream
from aspose.words_foss.model.bibliography.source import Source


class BibliographyXmlBuilder:
    __locales: dict[int, str]
    __locales_resource_name: str = "Aspose.Words.Resources.Bibliography.BibliographyLocales.xml"

    def __init__(self, name: str, defaultLcid: int) -> None:
        self.__sources: list[Source] = []
        self.__options: dict[str, str] = {}
        self.__name: str = name
        self.__default_lcid: int = defaultLcid

    @staticmethod
    def append_element(builder: IAnyXmlBuilder, element: KeyValuePair[str, str]) -> None:
        if element.value is not None:
            builder.write_element(element.key, element.value)
        else:
            builder.write_empty_element(element.key)

    @staticmethod
    def append_locale(builder: IAnyXmlBuilder, lcid: int) -> None:
        if BibliographyXmlBuilder.__locales is None:
            BibliographyXmlBuilder.__locales = BibliographyXmlBuilder.load_locales()
        if lcid in BibliographyXmlBuilder.__locales:
            builder.write_raw(BibliographyXmlBuilder.__locales[lcid])
        else:
            pass

    @staticmethod
    def append_locales(builder: IAnyXmlBuilder, defaultLcid: int, lcids: list[int]) -> None:
        builder.start_element("Locals")
        builder.write_element("DefaultLCID", defaultLcid)

        unique_lcids = HashSetGeneric(lcids)
        unique_lcids.add(defaultLcid)

        for lcid in unique_lcids:
            BibliographyXmlBuilder.append_locale(builder, lcid)

        builder.end_element()

    def build_xml(self) -> typing.IO[bytes]:
        stream = MemoryStream()
        builder = AnyXmlBuilder(stream, False)

        builder.start_document(self.__name)
        builder.write_attribute_string("xmlns:b", Bibliography.XmlNameSpace)
        builder.write_attribute_string("xmlns", Bibliography.XmlNameSpace)

        BibliographyXmlBuilder.append_locales(builder, self.__default_lcid, self.select_locales())

        for key, value in self.__options.items():
            BibliographyXmlBuilder.append_element(builder, KeyValuePair(key, value))

        for source in self.__sources:
            builder.write_raw(source.get_normalized_xml())

        builder.end_document()

        stream.position = 0
        return stream

    @staticmethod
    def load_locales() -> dict[int, str]:
        with fetch_resource_stream(BibliographyXmlBuilder.__locales_resource_name) as stream:
            reader = AnyXmlReader(stream, True)

            root_element = reader.local_name

            result: dict[int, str] = {}

            if reader.read_child(root_element):
                while not reader.is_end_element(root_element):

                    locale_xml = reader.read_outer_xml()
                    lcid = BibliographyXmlBuilder.read_lcid(locale_xml)

                    result[lcid] = locale_xml


            return result

    @staticmethod
    def read_lcid(xml: str) -> int:
        reader = AnyXmlReader(xml, None)
        return NumberParsing.parse_int32(
            reader.read_attribute("LCID", None), NumberStyles.Integer, None
        )

    def select_locales(self) -> list[int]:
        result: list[int] = []

        for source in self.__sources:
            if source.has_normalized_lcid:
                result.append(source.normalized_lcid)

        return result

    @overload
    def with_option_if(self, name: str, condition: bool, /) -> BibliographyXmlBuilder: ...
    @overload
    def with_option_if(self, name: str, value: str, /) -> BibliographyXmlBuilder: ...
    def with_option_if(self, name: str, condition: bool | str, /) -> BibliographyXmlBuilder:
        if isinstance(condition, bool):
            if condition:
                self.__options[name] = None
        elif condition is not None:
            self.__options[name] = condition

        return self

    def with_source(self, source: Source) -> BibliographyXmlBuilder:
        self.__sources.append(source)
        return self

    def with_sources(self, sources: list[Source]) -> BibliographyXmlBuilder:
        self.__sources.extend(sources)
        return self

    @classmethod
    def _static_init(cls) -> None:
        cls.__locales = None


BibliographyXmlBuilder._static_init()