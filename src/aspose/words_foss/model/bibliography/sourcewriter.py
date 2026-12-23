from __future__ import annotations
from typing import overload
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography import contributortypemapping
    from aspose.words_foss.model.bibliography import sourcetypemapping
    from aspose.foundation.xml.anyxmlbuilder import AnyXmlBuilder
    from aspose.words_foss.model.bibliography.contributor import Contributor
    from aspose.words_foss.model.bibliography.contributortype import ContributorType
    from aspose.words_foss.model.bibliography.corporate import Corporate
    from aspose.words_foss.model.bibliography.person import Person
    from aspose.words_foss.model.bibliography.personcollection import PersonCollection
    from aspose.words_foss.model.bibliography.source import Source
else:
    contributortypemapping = _lazy_import(globals(), 'contributortypemapping', 'aspose.words_foss.model.bibliography', 'contributortypemapping')
    sourcetypemapping = _lazy_import(globals(), 'sourcetypemapping', 'aspose.words_foss.model.bibliography', 'sourcetypemapping')
    Corporate = _lazy_import(globals(), 'Corporate', 'aspose.words_foss.model.bibliography.corporate', 'Corporate')
    PersonCollection = _lazy_import(globals(), 'PersonCollection', 'aspose.words_foss.model.bibliography.personcollection', 'PersonCollection')


def write(source: Source, builder: AnyXmlBuilder) -> None:
    builder.start_element("b:Source")

    write_attributes(source, builder)

    builder.end_element()


def write_attributes(source: Source, builder: AnyXmlBuilder) -> None:
    builder.write_optional_element("b:Tag", source.tag)
    builder.write_element("b:SourceType", sourcetypemapping.enum_to_string(source.source_type))
    builder.write_optional_element("b:LCID", source.lcid)
    builder.write_optional_element("b:Title", source.title)
    builder.write_optional_element("b:Year", source.year)
    builder.write_optional_element("b:City", source.city)
    builder.write_optional_element("b:Publisher", source.publisher)

    write_contributors(source, builder)

    builder.write_optional_element("b:StateProvince", source.state_or_province)
    builder.write_optional_element("b:CountryRegion", source.country_or_region)
    builder.write_optional_element("b:Volume", source.volume)
    builder.write_optional_element("b:NumberVolumes", source.number_volumes)
    builder.write_optional_element("b:ShortTitle", source.short_title)
    builder.write_optional_element("b:StandardNumber", source.standard_number)
    builder.write_optional_element("b:Pages", source.pages)
    builder.write_optional_element("b:Edition", source.edition)
    builder.write_optional_element("b:Comments", source.comments)
    builder.write_optional_element("b:Medium", source.medium)
    builder.write_optional_element("b:YearAccessed", source.year_accessed)
    builder.write_optional_element("b:MonthAccessed", source.month_accessed)
    builder.write_optional_element("b:DayAccessed", source.day_accessed)
    builder.write_optional_element("b:URL", source.url)
    builder.write_optional_element("b:DOI", source.doi)
    builder.write_optional_element("b:Guid", source.guid)
    builder.write_optional_element("b:Department", source.department)
    builder.write_optional_element("b:Institution", source.institution)
    builder.write_optional_element("b:ThesisType", source.thesis_type)
    builder.write_optional_element("b:CaseNumber", source.case_number)
    builder.write_optional_element("b:Court", source.court)
    builder.write_optional_element("b:PeriodicalTitle", source.periodical_title)
    builder.write_optional_element("b:PublicationTitle", source.publication_title)
    builder.write_optional_element("b:InternetSiteTitle", source.internet_site_title)
    builder.write_optional_element("b:Theater", source.theater)
    builder.write_optional_element("b:Month", source.month)
    builder.write_optional_element("b:Day", source.day)
    builder.write_optional_element("b:AbbreviatedCaseNumber", source.abbreviated_case_number)
    builder.write_optional_element("b:AlbumTitle", source.album_title)
    builder.write_optional_element("b:BookTitle", source.book_title)
    builder.write_optional_element("b:Broadcaster", source.broadcaster)
    builder.write_optional_element("b:BroadcastTitle", source.broadcast_title)
    builder.write_optional_element("b:ChapterNumber", source.chapter_number)
    builder.write_optional_element("b:ConferenceName", source.conference_name)
    builder.write_optional_element("b:Distributor", source.distributor)
    builder.write_optional_element("b:Issue", source.issue)
    builder.write_optional_element("b:JournalName", source.journal_name)
    builder.write_optional_element("b:PatentNumber", source.patent_number)
    builder.write_optional_element("b:ProductionCompany", source.production_company)
    builder.write_optional_element("b:RecordingNumber", source.recording_number)
    builder.write_optional_element("b:Reporter", source.reporter)
    builder.write_optional_element("b:Station", source.station)
    builder.write_optional_element("b:Type", source.type_)
    builder.write_optional_element("b:Version", source.version)
    builder.write_optional_element("b:RefOrder", source.ref_order)


@overload
def write_contributor(contributor: Contributor, contributorType: ContributorType, builder: AnyXmlBuilder, /) -> None: ...
@overload
def write_contributor(contributor: Contributor, builder: AnyXmlBuilder, /) -> None: ...
def write_contributor(contributor: Contributor, contributorType: ContributorType | AnyXmlBuilder, builder: AnyXmlBuilder = ..., /) -> None:
    if builder is ...:
        # two-argument form: the builder arrives in the second place
        target = contributorType
        if isinstance(contributor, Corporate):
            write_corporate_contributor(contributor, target)
            return
        if isinstance(contributor, PersonCollection):
            write_person_collection_contributor(contributor, target)
            return
        return

    builder.start_element("b:" + contributortypemapping.enum_to_string(contributorType))

    write_contributor(contributor, builder)

    builder.end_element()


def write_contributors(source: Source, builder: AnyXmlBuilder) -> None:
    if source.contributors.is_empty:
        return

    builder.start_element("b:Author")

    for contributor_type in source.contributors.contributor_types:
        write_contributor(
            source.contributors.get_contributor(contributor_type),
            contributor_type,
            builder)

    builder.end_element()


def write_corporate_contributor(corporate: Corporate, builder: AnyXmlBuilder) -> None:
    builder.write_element("b:Corporate", corporate.name)


def write_person_collection_contributor(personCollection: PersonCollection, builder: AnyXmlBuilder) -> None:
    builder.start_element("b:NameList")

    for person in personCollection:
        write_person_contributor(person, builder)

    builder.end_element()


def write_person_contributor(person: Person, builder: AnyXmlBuilder) -> None:
    builder.start_element("b:Person")

    builder.write_optional_element("b:Last", person.last)
    builder.write_optional_element("b:First", person.first)
    builder.write_optional_element("b:Middle", person.middle)

    builder.end_element()