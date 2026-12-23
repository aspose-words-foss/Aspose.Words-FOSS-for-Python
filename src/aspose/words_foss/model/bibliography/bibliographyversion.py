from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.bibliography import Bibliography
    from aspose.words_foss.model.bibliography.contributor import Contributor
    from aspose.words_foss.model.bibliography.corporate import Corporate
    from aspose.words_foss.model.bibliography.person import Person
    from aspose.words_foss.model.bibliography.personcollection import PersonCollection
    from aspose.words_foss.model.bibliography.source import Source
else:
    Bibliography = _lazy_import(globals(), 'Bibliography', 'aspose.words_foss.model.bibliography.bibliography', 'Bibliography')
    Contributor = _lazy_import(globals(), 'Contributor', 'aspose.words_foss.model.bibliography.contributor', 'Contributor')
    Corporate = _lazy_import(globals(), 'Corporate', 'aspose.words_foss.model.bibliography.corporate', 'Corporate')
    Person = _lazy_import(globals(), 'Person', 'aspose.words_foss.model.bibliography.person', 'Person')
    PersonCollection = _lazy_import(globals(), 'PersonCollection', 'aspose.words_foss.model.bibliography.personcollection', 'PersonCollection')
    Source = _lazy_import(globals(), 'Source', 'aspose.words_foss.model.bibliography.source', 'Source')


@overload
def calculate(bibliography: Bibliography, /) -> int: ...
@overload
def calculate(source: Source, /) -> int: ...
@overload
def calculate(contributor: Contributor, /) -> int: ...
@overload
def calculate(corporate: Corporate, /) -> int: ...
@overload
def calculate(contributor: PersonCollection, /) -> int: ...
@overload
def calculate(person: Person, /) -> int: ...
@overload
def calculate(version: int, value: str, /) -> int: ...
@overload
def calculate(version: int, value: int, /) -> int: ...
def calculate(bibliography: Bibliography | Source | Contributor | Corporate | PersonCollection | Person | int, value: str | int = ..., /) -> int:
    if value is not ...:
        version = bibliography
        if value is None:
            return calculate(version, 0)
        if isinstance(value, str):
            return calculate(version, ((hash(value) + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return ((((version * 397) ^ value) + 0x80000000) & 0xFFFFFFFF) - 0x80000000

    if isinstance(bibliography, Bibliography):
        version = 0
        version = calculate(version, bibliography.bibliography_style)
        for source in bibliography.sources:
            version = calculate(version, calculate(source))
        return version

    if isinstance(bibliography, Source):
        source = bibliography
        version = 0
        version = calculate(version, source.lcid)
        version = calculate(version, int(source.source_type))
        version = calculate(version, source.abbreviated_case_number)
        version = calculate(version, source.album_title)
        version = calculate(version, source.book_title)
        version = calculate(version, source.broadcaster)
        version = calculate(version, source.broadcast_title)
        version = calculate(version, source.case_number)
        version = calculate(version, source.chapter_number)
        version = calculate(version, source.city)
        version = calculate(version, source.comments)
        version = calculate(version, source.conference_name)
        version = calculate(version, source.country_or_region)
        version = calculate(version, source.court)
        version = calculate(version, source.day)
        version = calculate(version, source.day_accessed)
        version = calculate(version, source.department)
        version = calculate(version, source.distributor)
        version = calculate(version, source.edition)
        version = calculate(version, source.guid)
        version = calculate(version, source.institution)
        version = calculate(version, source.internet_site_title)
        version = calculate(version, source.issue)
        version = calculate(version, source.journal_name)
        version = calculate(version, source.medium)
        version = calculate(version, source.month)
        version = calculate(version, source.month_accessed)
        version = calculate(version, source.number_volumes)
        version = calculate(version, source.pages)
        version = calculate(version, source.patent_number)
        version = calculate(version, source.periodical_title)
        version = calculate(version, source.production_company)
        version = calculate(version, source.publication_title)
        version = calculate(version, source.publisher)
        version = calculate(version, source.recording_number)
        version = calculate(version, source.ref_order)
        version = calculate(version, source.reporter)
        version = calculate(version, source.short_title)
        version = calculate(version, source.standard_number)
        version = calculate(version, source.state_or_province)
        version = calculate(version, source.station)
        version = calculate(version, source.tag)
        version = calculate(version, source.theater)
        version = calculate(version, source.thesis_type)
        version = calculate(version, source.title)
        version = calculate(version, source.type_)
        version = calculate(version, source.url)
        version = calculate(version, source.version)
        version = calculate(version, source.volume)
        version = calculate(version, source.year)
        version = calculate(version, source.year_accessed)
        version = calculate(version, source.doi)
        for contributor in source.contributors:
            version = calculate(version, calculate(contributor))
        return version

    if isinstance(bibliography, Corporate):
        return calculate(0, bibliography.name)

    if isinstance(bibliography, PersonCollection):
        version = 0
        for person in bibliography:
            version = calculate(version, calculate(person))
        return version

    if isinstance(bibliography, Person):
        person = bibliography
        version = 0
        version = calculate(version, person.last)
        version = calculate(version, person.first)
        version = calculate(version, person.middle)
        return version

    if isinstance(bibliography, Contributor):
        return 0

    raise TypeError("calculate: no overload takes this argument")