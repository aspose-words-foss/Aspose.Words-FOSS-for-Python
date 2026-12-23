from __future__ import annotations

import copy
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.foundation.common import systempal
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.model.bibliography.contributorcollection import ContributorCollection
    from dotnet.encoding import MemoryStream
    from dotnet.encoding import StreamReader
    from dotnet.globalization import NumberFormatting
    from aspose.words_foss.model.bibliography.person import Person
    from aspose.words_foss.model.bibliography.personcollection import PersonCollection
    from aspose.words_foss.model.bibliography.sourcetype import SourceType
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    systempal = _lazy_import(globals(), 'systempal', 'aspose.foundation.common', 'systempal')
    AnyXmlBuilder = _lazy_import(globals(), 'AnyXmlBuilder', 'aspose.foundation.xml.anyxmlbuilder', 'AnyXmlBuilder')
    ContributorCollection = _lazy_import(globals(), 'ContributorCollection', 'aspose.words_foss.model.bibliography.contributorcollection', 'ContributorCollection')
    MemoryStream = _lazy_import(globals(), 'MemoryStream', 'dotnet.encoding', 'MemoryStream')
    StreamReader = _lazy_import(globals(), 'StreamReader', 'dotnet.encoding', 'StreamReader')
    NumberFormatting = _lazy_import(globals(), 'NumberFormatting', 'dotnet.globalization', 'NumberFormatting')
    PersonCollection = _lazy_import(globals(), 'PersonCollection', 'aspose.words_foss.model.bibliography.personcollection', 'PersonCollection')
    SourceType = _lazy_import(globals(), 'SourceType', 'aspose.words_foss.model.bibliography.sourcetype', 'SourceType')


class Source:
    @overload
    def __init__(self, tag: str, sourceType: SourceType, /) -> None: ...

    @overload
    def __init__(self, xml: str, /) -> None: ...

    @overload
    def __init__(self) -> None: ...

    def __init__(self, tag: str = ..., sourceType: SourceType = ..., /) -> None:
        self.__lcid: str = None
        self.__xml: str = None
        self.__versions: int = 0
        self.__abbreviated_case_number: str = None
        self.__album_title: str = None
        self.__book_title: str = None
        self.__broadcast_title: str = None
        self.__broadcaster: str = None
        self.__case_number: str = None
        self.__chapter_number: str = None
        self.__city: str = None
        self.__comments: str = None
        self.__conference_name: str = None
        self.__country_or_region: str = None
        self.__court: str = None
        self.__day: str = None
        self.__day_accessed: str = None
        self.__department: str = None
        self.__distributor: str = None
        self.__doi: str = None
        self.__edition: str = None
        self.__guid: str = None
        self.__institution: str = None
        self.__internet_site_title: str = None
        self.__issue: str = None
        self.__journal_name: str = None
        self.__medium: str = None
        self.__month: str = None
        self.__month_accessed: str = None
        self.__number_volumes: str = None
        self.__pages: str = None
        self.__patent_number: str = None
        self.__periodical_title: str = None
        self.__production_company: str = None
        self.__publication_title: str = None
        self.__publisher: str = None
        self.__recording_number: str = None
        self.__ref_order: str = None
        self.__reporter: str = None
        self.__short_title: str = None
        self.__standard_number: str = None
        self.__state_or_province: str = None
        self.__station: str = None
        self.__tag: str = None
        self.__theater: str = None
        self.__thesis_type: str = None
        self.__title: str = None
        self.__type: str = None
        self.__url: str = None
        self.__version: str = None
        self.__volume: str = None
        self.__year: str = None
        self.__year_accessed: str = None
        self.__has_normalized_lcid: bool = False
        self.__normalized_lcid: int = 0
        self.__source_type: SourceType = SourceType(0)
        self.__contributors: ContributorCollection = ContributorCollection()
        if tag is ...:
            return
        if sourceType is ...:
            xml = tag
            self.__xml = xml
            from aspose.words_foss.model.bibliography import sourcereader
            sourcereader.read(self, xml)
        else:
            self.__tag = tag
            self.__source_type = sourceType
        from aspose.words_foss.model.bibliography import bibliographyversion
        self.__versions = bibliographyversion.calculate(self)

    @property
    def abbreviated_case_number(self) -> str:
        return self.__abbreviated_case_number

    @abbreviated_case_number.setter
    def abbreviated_case_number(self, value: str) -> None:
        self.__abbreviated_case_number = value

    @property
    def album_title(self) -> str:
        return self.__album_title

    @album_title.setter
    def album_title(self, value: str) -> None:
        self.__album_title = value

    @property
    def book_title(self) -> str:
        return self.__book_title

    @book_title.setter
    def book_title(self, value: str) -> None:
        self.__book_title = value

    @property
    def broadcast_title(self) -> str:
        return self.__broadcast_title

    @broadcast_title.setter
    def broadcast_title(self, value: str) -> None:
        self.__broadcast_title = value

    @property
    def broadcaster(self) -> str:
        return self.__broadcaster

    @broadcaster.setter
    def broadcaster(self, value: str) -> None:
        self.__broadcaster = value

    @property
    def case_number(self) -> str:
        return self.__case_number

    @case_number.setter
    def case_number(self, value: str) -> None:
        self.__case_number = value

    @property
    def chapter_number(self) -> str:
        return self.__chapter_number

    @chapter_number.setter
    def chapter_number(self, value: str) -> None:
        self.__chapter_number = value

    @property
    def city(self) -> str:
        return self.__city

    @city.setter
    def city(self, value: str) -> None:
        self.__city = value

    def clone(self) -> Source:
        lhs = copy.copy(self)
        lhs.contributors = self.__contributors.clone()
        return lhs

    @property
    def comments(self) -> str:
        return self.__comments

    @comments.setter
    def comments(self, value: str) -> None:
        self.__comments = value

    @property
    def conference_name(self) -> str:
        return self.__conference_name

    @conference_name.setter
    def conference_name(self, value: str) -> None:
        self.__conference_name = value

    @property
    def contributors(self) -> ContributorCollection:
        return self.__contributors

    @contributors.setter
    def contributors(self, value: ContributorCollection) -> None:
        self.__contributors = value

    @property
    def country_or_region(self) -> str:
        return self.__country_or_region

    @country_or_region.setter
    def country_or_region(self, value: str) -> None:
        self.__country_or_region = value

    @property
    def court(self) -> str:
        return self.__court

    @court.setter
    def court(self, value: str) -> None:
        self.__court = value

    @property
    def day(self) -> str:
        return self.__day

    @day.setter
    def day(self, value: str) -> None:
        self.__day = value

    @property
    def day_accessed(self) -> str:
        return self.__day_accessed

    @day_accessed.setter
    def day_accessed(self, value: str) -> None:
        self.__day_accessed = value

    @property
    def department(self) -> str:
        return self.__department

    @department.setter
    def department(self, value: str) -> None:
        self.__department = value

    @property
    def distributor(self) -> str:
        return self.__distributor

    @distributor.setter
    def distributor(self, value: str) -> None:
        self.__distributor = value

    @property
    def doi(self) -> str:
        return self.__doi

    @doi.setter
    def doi(self, value: str) -> None:
        self.__doi = value

    @property
    def edition(self) -> str:
        return self.__edition

    @edition.setter
    def edition(self, value: str) -> None:
        self.__edition = value

    def expand_persons(self) -> list[Person]:
        result: list[Person] = []
        for author in self.__contributors:
            persons = author if isinstance(author, PersonCollection) else None
            if persons is not None:
                result.extend(persons)
        return result

    def get_normalized_xml(self) -> str:
        if not self.has_normalized_lcid:
            return self.xml
        normalized = NumberFormatting.int32(self.__normalized_lcid, None, None)
        if normalized == self.lcid:
            return self.xml
        old = "<b:LCID>" + ("" if self.lcid is None else self.lcid) + "</b:LCID>"
        new = "<b:LCID>" + normalized + "</b:LCID>"
        return self.xml.replace(old, new)

    @property
    def guid(self) -> str:
        return self.__guid

    @guid.setter
    def guid(self, value: str) -> None:
        self.__guid = value

    @property
    def has_normalized_lcid(self) -> bool:
        return self.__has_normalized_lcid

    @has_normalized_lcid.setter
    def has_normalized_lcid(self, value: bool) -> None:
        self.__has_normalized_lcid = value

    @property
    def institution(self) -> str:
        return self.__institution

    @institution.setter
    def institution(self, value: str) -> None:
        self.__institution = value

    @property
    def internet_site_title(self) -> str:
        return self.__internet_site_title

    @internet_site_title.setter
    def internet_site_title(self, value: str) -> None:
        self.__internet_site_title = value

    @property
    def issue(self) -> str:
        return self.__issue

    @issue.setter
    def issue(self, value: str) -> None:
        self.__issue = value

    @property
    def journal_name(self) -> str:
        return self.__journal_name

    @journal_name.setter
    def journal_name(self, value: str) -> None:
        self.__journal_name = value

    @property
    def lcid(self) -> str:
        return self.__lcid

    @lcid.setter
    def lcid(self, value: str) -> None:
        if self.__lcid == value:
            return
        self.__lcid = value
        self.normalize_locale()

    @property
    def medium(self) -> str:
        return self.__medium

    @medium.setter
    def medium(self, value: str) -> None:
        self.__medium = value

    @property
    def month(self) -> str:
        return self.__month

    @month.setter
    def month(self, value: str) -> None:
        self.__month = value

    @property
    def month_accessed(self) -> str:
        return self.__month_accessed

    @month_accessed.setter
    def month_accessed(self, value: str) -> None:
        self.__month_accessed = value

    def normalize_locale(self) -> None:
        lcid = formatterpal.parse_nullable_int(self.lcid)
        culture = (
            systempal.try_get_culture(lcid.value)
            if lcid.has_value
            else systempal.try_get_culture(self.lcid)
        )
        if culture is not None:
            self.__normalized_lcid = culture.LCID
            self.__has_normalized_lcid = True
        else:
            self.__has_normalized_lcid = False

    @property
    def normalized_lcid(self) -> int:
        return self.__normalized_lcid

    @normalized_lcid.setter
    def normalized_lcid(self, value: int) -> None:
        self.__normalized_lcid = value

    @property
    def number_volumes(self) -> str:
        return self.__number_volumes

    @number_volumes.setter
    def number_volumes(self, value: str) -> None:
        self.__number_volumes = value

    @property
    def pages(self) -> str:
        return self.__pages

    @pages.setter
    def pages(self, value: str) -> None:
        self.__pages = value

    @property
    def patent_number(self) -> str:
        return self.__patent_number

    @patent_number.setter
    def patent_number(self, value: str) -> None:
        self.__patent_number = value

    @property
    def periodical_title(self) -> str:
        return self.__periodical_title

    @periodical_title.setter
    def periodical_title(self, value: str) -> None:
        self.__periodical_title = value

    @property
    def production_company(self) -> str:
        return self.__production_company

    @production_company.setter
    def production_company(self, value: str) -> None:
        self.__production_company = value

    @property
    def publication_title(self) -> str:
        return self.__publication_title

    @publication_title.setter
    def publication_title(self, value: str) -> None:
        self.__publication_title = value

    @property
    def publisher(self) -> str:
        return self.__publisher

    @publisher.setter
    def publisher(self, value: str) -> None:
        self.__publisher = value

    @property
    def recording_number(self) -> str:
        return self.__recording_number

    @recording_number.setter
    def recording_number(self, value: str) -> None:
        self.__recording_number = value

    @property
    def ref_order(self) -> str:
        return self.__ref_order

    @ref_order.setter
    def ref_order(self, value: str) -> None:
        self.__ref_order = value

    @property
    def reporter(self) -> str:
        return self.__reporter

    @reporter.setter
    def reporter(self, value: str) -> None:
        self.__reporter = value

    @property
    def short_title(self) -> str:
        return self.__short_title

    @short_title.setter
    def short_title(self, value: str) -> None:
        self.__short_title = value

    @property
    def source_type(self) -> SourceType:
        return self.__source_type

    @source_type.setter
    def source_type(self, value: SourceType) -> None:
        self.__source_type = value

    @property
    def standard_number(self) -> str:
        return self.__standard_number

    @standard_number.setter
    def standard_number(self, value: str) -> None:
        self.__standard_number = value

    @property
    def state_or_province(self) -> str:
        return self.__state_or_province

    @state_or_province.setter
    def state_or_province(self, value: str) -> None:
        self.__state_or_province = value

    @property
    def station(self) -> str:
        return self.__station

    @station.setter
    def station(self, value: str) -> None:
        self.__station = value

    @property
    def tag(self) -> str:
        return self.__tag

    @tag.setter
    def tag(self, value: str) -> None:
        self.__tag = value

    @property
    def theater(self) -> str:
        return self.__theater

    @theater.setter
    def theater(self, value: str) -> None:
        self.__theater = value

    @property
    def thesis_type(self) -> str:
        return self.__thesis_type

    @thesis_type.setter
    def thesis_type(self, value: str) -> None:
        self.__thesis_type = value

    @property
    def title(self) -> str:
        return self.__title

    @title.setter
    def title(self, value: str) -> None:
        self.__title = value

    @property
    def type_(self) -> str:
        return self.__type

    @type_.setter
    def type_(self, value: str) -> None:
        self.__type = value

    @property
    def url(self) -> str:
        return self.__url

    @url.setter
    def url(self, value: str) -> None:
        self.__url = value

    @property
    def version(self) -> str:
        return self.__version

    @version.setter
    def version(self, value: str) -> None:
        self.__version = value

    @property
    def volume(self) -> str:
        return self.__volume

    @volume.setter
    def volume(self, value: str) -> None:
        self.__volume = value

    @property
    def xml(self) -> str:
        from aspose.words_foss.model.bibliography import bibliographyversion
        from aspose.words_foss.model.bibliography import sourcewriter
        version = bibliographyversion.calculate(self)
        if self.__xml is not None and self.__versions == version:
            return self.__xml
        with MemoryStream() as stream:
            builder = AnyXmlBuilder(stream, True)
            sourcewriter.write(self, builder)
            builder.flush()
            stream.position = 0
            with StreamReader(stream) as reader:
                self.__xml = reader.read_to_end()
        self.__versions = version
        return self.__xml

    @property
    def year(self) -> str:
        return self.__year

    @year.setter
    def year(self, value: str) -> None:
        self.__year = value

    @property
    def year_accessed(self) -> str:
        return self.__year_accessed

    @year_accessed.setter
    def year_accessed(self, value: str) -> None:
        self.__year_accessed = value

    type = type_


from inspect import getattr_static as _static

Source.__init__ = _api.keywords(_static(Source, '__init__'), False, [['tag', 'sourceType'], ['xml'], []])
