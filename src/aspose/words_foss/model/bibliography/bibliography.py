from __future__ import annotations

import typing
from typing import overload

from aspose.words_foss.model.document.document import Document
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography import bibliographyreader
    from aspose.words_foss import resourceutil
    from aspose.foundation.xml.xsltransform import XslTransform
    from aspose.words_foss.model.markup.customxmlpart import CustomXmlPart
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.bibliography.source import Source
else:
    bibliographyreader = _lazy_import(globals(), 'bibliographyreader', 'aspose.words_foss.model.bibliography', 'bibliographyreader')
    resourceutil = _lazy_import(globals(), 'resourceutil', 'aspose.words_foss', 'resourceutil')
    XslTransform = _lazy_import(globals(), 'XslTransform', 'aspose.foundation.xml.xsltransform', 'XslTransform')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')


class Bibliography:
    class BibliographyStyleInfo:
        def __init__(self, name: str, version: str) -> None:
            self.__name: str = name
            self.__version: str = version

        @property
        def name(self) -> str:
            return self.__name

        @property
        def version(self) -> str:
            return self.__version

    __built_in_styles: dict[str, Bibliography.BibliographyStyleInfo]
    XmlNameSpace: str = "http://schemas.openxmlformats.org/officeDocument/2006/bibliography"

    @overload
    def __init__(self, document: Document, /) -> None: ...
    @overload
    def __init__(self, document: Document, customXmlPart: CustomXmlPart, version: int, /) -> None: ...
    def __init__(self, document: Document, customXmlPart: CustomXmlPart = ..., version: int = ..., /) -> None:
        self.__transform: XslTransform = None
        self.__is_transform_initialized: bool = False
        self.__custom_xml_part: CustomXmlPart = None
        self.__bibliography_style: str = None
        self.__versions: int = 0
        self.__document: Document = document
        self.__sources: list[Source] = []
        self.__style_name: str = None
        self.__version: str = None
        if customXmlPart is ...:
            from aspose.words_foss.model.bibliography import bibliographyversion
            self.__custom_xml_part = bibliographyreader.read(self, document)
            self.__versions = bibliographyversion.calculate(self)
        else:
            self.__custom_xml_part = customXmlPart
            self.__versions = version

    @property
    def bibliography_style(self) -> str:
        return self.__bibliography_style

    @bibliography_style.setter
    def bibliography_style(self, value: str) -> None:
        if self.__bibliography_style == value:
            return
        self.__bibliography_style = value
        bibliography_style_info = (
            Bibliography.get_built_in_style_info(self.__bibliography_style)
            if self.__bibliography_style is not None
            else None
        )
        if bibliography_style_info is not None:
            self.style_name = bibliography_style_info.name
            self.version = bibliography_style_info.version
        else:
            self.style_name = None
            self.version = None

    def clone(self, document: Document) -> Bibliography:
        custom_xml_part = (
            document.custom_xml_parts.get_by_id(self.__custom_xml_part.id)
            if self.__custom_xml_part is not None
            else None
        )
        lhs = Bibliography(document, custom_xml_part, self.__versions)
        lhs.bibliography_style = self.bibliography_style
        lhs.style_name = self.style_name
        lhs.version = self.version
        for source in self.sources:
            lhs.sources.append(source.clone())
        return lhs

    def ensure_transform(self) -> bool:
        if self.__is_transform_initialized:
            return self.__transform is not None
        self.__is_transform_initialized = True
        if not self.bibliography_style:
            return False
        style = Bibliography.load_style(self.bibliography_style, self.__document)
        if style is None:
            return False
        with style:
            self.__transform = XslTransform()
            self.__transform.load(style)
        return True

    @staticmethod
    def get_built_in_style_info(style: str) -> Bibliography.BibliographyStyleInfo:
        invariant_style = style.lstrip("\\").lower()
        return Bibliography.__built_in_styles.get(invariant_style)

    @staticmethod
    def load_built_in_style(style: str) -> typing.IO[bytes]:
        invariant_style = style.lstrip("\\").lower()
        if invariant_style in Bibliography.__built_in_styles:
            return resourceutil.fetch_resource_stream(
                "Aspose.Words.Resources.Bibliography." + invariant_style
            )
        return None

    @staticmethod
    def load_style(style: str, document: Document) -> typing.IO[bytes]:
        result = Bibliography.load_user_provided_style(style, document)
        if result is None:
            result = Bibliography.load_built_in_style(style)
        return result

    @staticmethod
    def load_user_provided_style(style: str, document: Document) -> typing.IO[bytes]:
        provider = document.field_options.bibliography_styles_provider
        if provider is None:
            return None
        return provider.get_style(style)

    def save(self) -> None:
        from aspose.words_foss.model.bibliography import bibliographyversion
        from aspose.words_foss.model.bibliography import bibliographywriter
        version = bibliographyversion.calculate(self)
        if self.__versions == version:
            return
        self.__custom_xml_part = bibliographywriter.write(
            self, self.__document, self.__custom_xml_part
        )
        self.__versions = version

    @property
    def sources(self) -> list[Source]:
        return self.__sources

    @property
    def style_name(self) -> str:
        return self.__style_name

    @style_name.setter
    def style_name(self, value: str) -> None:
        self.__style_name = value

    def transform(self, xml: typing.IO[bytes]) -> typing.IO[bytes]:
        if not self.ensure_transform():
            raise InvalidOperationException()
        return self.transform_safe(xml)

    def transform_safe(self, xml: typing.IO[bytes]) -> typing.IO[bytes]:
        try:
            return self.__transform.transform(xml)
        except Exception:
            return None

    @property
    def version(self) -> str:
        return self.__version

    @version.setter
    def version(self, value: str) -> None:
        self.__version = value

    @classmethod
    def _static_init(cls) -> None:
        cls.__built_in_styles = {
            "apasixtheditionofficeonline.xsl": cls.BibliographyStyleInfo("APA", "6"),
            "chicago.xsl": cls.BibliographyStyleInfo("Chicago", "16"),
            "gb.xsl": cls.BibliographyStyleInfo("GB7714", "2005"),
            "gostname.xsl": cls.BibliographyStyleInfo("GOST - Name Sort", "2003"),
            "gosttitle.xsl": cls.BibliographyStyleInfo("GOST - Title Sort", "2003"),
            "harvardanglia2008officeonline.xsl": cls.BibliographyStyleInfo("Harvard - Anglia", "2008"),
            "iso690.xsl": cls.BibliographyStyleInfo("ISO 690 - First Element and Date", "1987"),
            "iso690nmerical.xsl": cls.BibliographyStyleInfo("ISO 690 - Numerical Reference", "1987"),
            "mlaseventheditionofficeonline.xsl": cls.BibliographyStyleInfo("MLA", "7"),
            "sist02.xsl": cls.BibliographyStyleInfo("SIST02", "2003"),
            "turabian.xsl": cls.BibliographyStyleInfo("Turabian", "6"),
            "ieee2006officeonline.xsl": cls.BibliographyStyleInfo("IEEE", "2006"),
        }


Bibliography._static_init()


from inspect import getattr_static as _static

Bibliography.__init__ = _api.keywords(_static(Bibliography, '__init__'), False, [['document'], ['document', 'customXmlPart', 'version']])
