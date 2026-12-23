from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography import contributortypemapping
    from aspose.words_foss.model.bibliography import sourcetypemapping
    from aspose.foundation.xml.anyxmlreader import AnyXmlReader
    from aspose.words_foss.model.bibliography.contributor import Contributor
    from aspose.words_foss.model.bibliography.contributorcollection import ContributorCollection
    from aspose.words_foss.model.bibliography.corporate import Corporate
    from aspose.words_foss.model.bibliography.person import Person
    from aspose.words_foss.model.bibliography.personcollection import PersonCollection
    from aspose.words_foss.model.bibliography.source import Source
else:
    contributortypemapping = _lazy_import(globals(), 'contributortypemapping', 'aspose.words_foss.model.bibliography', 'contributortypemapping')
    sourcetypemapping = _lazy_import(globals(), 'sourcetypemapping', 'aspose.words_foss.model.bibliography', 'sourcetypemapping')
    AnyXmlReader = _lazy_import(globals(), 'AnyXmlReader', 'aspose.foundation.xml.anyxmlreader', 'AnyXmlReader')
    Corporate = _lazy_import(globals(), 'Corporate', 'aspose.words_foss.model.bibliography.corporate', 'Corporate')
    Person = _lazy_import(globals(), 'Person', 'aspose.words_foss.model.bibliography.person', 'Person')
    PersonCollection = _lazy_import(globals(), 'PersonCollection', 'aspose.words_foss.model.bibliography.personcollection', 'PersonCollection')


def read(source: Source, xml: str) -> None:
    reader = AnyXmlReader(xml, None)
    while reader.read_child("Source"):
        name = reader.local_name
        if name == "AbbreviatedCaseNumber":
            source.abbreviated_case_number = reader.read_string()
        elif name == "AlbumTitle":
            source.album_title = reader.read_string()
        elif name == "BookTitle":
            source.book_title = reader.read_string()
        elif name == "Broadcaster":
            source.broadcaster = reader.read_string()
        elif name == "BroadcastTitle":
            source.broadcast_title = reader.read_string()
        elif name == "CaseNumber":
            source.case_number = reader.read_string()
        elif name == "ChapterNumber":
            source.chapter_number = reader.read_string()
        elif name == "City":
            source.city = reader.read_string()
        elif name == "Comments":
            source.comments = reader.read_string()
        elif name == "ConferenceName":
            source.conference_name = reader.read_string()
        elif name == "CountryRegion":
            source.country_or_region = reader.read_string()
        elif name == "Court":
            source.court = reader.read_string()
        elif name == "Day":
            source.day = reader.read_string()
        elif name == "DayAccessed":
            source.day_accessed = reader.read_string()
        elif name == "Department":
            source.department = reader.read_string()
        elif name == "Distributor":
            source.distributor = reader.read_string()
        elif name == "Edition":
            source.edition = reader.read_string()
        elif name == "Guid":
            source.guid = reader.read_string()
        elif name == "Institution":
            source.institution = reader.read_string()
        elif name == "InternetSiteTitle":
            source.internet_site_title = reader.read_string()
        elif name == "Issue":
            source.issue = reader.read_string()
        elif name == "JournalName":
            source.journal_name = reader.read_string()
        elif name == "LCID":
            source.lcid = reader.read_string()
        elif name == "Medium":
            source.medium = reader.read_string()
        elif name == "Month":
            source.month = reader.read_string()
        elif name == "MonthAccessed":
            source.month_accessed = reader.read_string()
        elif name == "NumberVolumes":
            source.number_volumes = reader.read_string()
        elif name == "Pages":
            source.pages = reader.read_string()
        elif name == "PatentNumber":
            source.patent_number = reader.read_string()
        elif name == "PeriodicalTitle":
            source.periodical_title = reader.read_string()
        elif name == "ProductionCompany":
            source.production_company = reader.read_string()
        elif name == "PublicationTitle":
            source.publication_title = reader.read_string()
        elif name == "Publisher":
            source.publisher = reader.read_string()
        elif name == "RecordingNumber":
            source.recording_number = reader.read_string()
        elif name == "RefOrder":
            source.ref_order = reader.read_string()
        elif name == "Reporter":
            source.reporter = reader.read_string()
        elif name == "ShortTitle":
            source.short_title = reader.read_string()
        elif name == "StandardNumber":
            source.standard_number = reader.read_string()
        elif name == "StateProvince":
            source.state_or_province = reader.read_string()
        elif name == "Station":
            source.station = reader.read_string()
        elif name == "Tag":
            source.tag = reader.read_string()
        elif name == "Theater":
            source.theater = reader.read_string()
        elif name == "ThesisType":
            source.thesis_type = reader.read_string()
        elif name == "Title":
            source.title = reader.read_string()
        elif name == "Type":
            source.type_ = reader.read_string()
        elif name == "URL":
            source.url = reader.read_string()
        elif name == "Version":
            source.version = reader.read_string()
        elif name == "Volume":
            source.volume = reader.read_string()
        elif name == "Year":
            source.year = reader.read_string()
        elif name == "YearAccessed":
            source.year_accessed = reader.read_string()
        elif name == "DOI":
            source.doi = reader.read_string()
        elif name == "SourceType":
            source.source_type = sourcetypemapping.string_to_enum(reader.read_string())
        elif name == "Author":
            read_contributors(reader, source.contributors)


def read_contributor(reader: AnyXmlReader) -> Contributor:
    contributor = None
    local_name = reader.local_name
    while reader.read_child(local_name):
        name = reader.local_name
        if name == "NameList":
            contributor = read_persons(reader)
        elif name == "Corporate":
            contributor = read_corporate(reader)
    return contributor


def read_contributors(reader: AnyXmlReader, contributors: ContributorCollection) -> None:
    while reader.read_child("Author"):
        ok, contributor_type = contributortypemapping.try_string_to_enum(reader.local_name)
        if ok:
            contributor = read_contributor(reader)
            if contributor is not None:
                contributors.set_contributor(contributor_type, contributor)


def read_corporate(reader: AnyXmlReader) -> Corporate:
    return Corporate(reader.read_string())


def read_person(reader: AnyXmlReader) -> Person:
    first = None
    last = None
    middle = None
    while reader.read_child("Person"):
        name = reader.local_name
        if name == "Last":
            last = reader.read_string()
        elif name == "First":
            first = reader.read_string()
        elif name == "Middle":
            middle = reader.read_string()
    return Person(last, first, middle)


def read_persons(reader: AnyXmlReader) -> PersonCollection:
    persons = PersonCollection()
    while reader.read_child("NameList"):
        name = reader.local_name
        if name == "Person":
            persons.add(read_person(reader))
    return persons