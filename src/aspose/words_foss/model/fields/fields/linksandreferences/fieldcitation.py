from __future__ import annotations
from aspose.words_foss.model.fields.field import Field
from aspose.words_foss.model.fields.fields.linksandreferences.fieldcitation_partial_part_1 import FieldCitation_partial_part_1
from aspose.words_foss.model.fields.fieldcode.ifieldcodetokeninfoprovider import IFieldCodeTokenInfoProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.generic.hashsetgeneric import HashSetGeneric
    from aspose.foundation.collections.generic.isetgeneric import ISetGeneric
    from aspose.words_foss.model.bibliography.person import Person
    from aspose.words_foss.model.bibliography.source import Source
else:
    HashSetGeneric = _lazy_import(globals(), 'HashSetGeneric', 'aspose.foundation.collections.generic.hashsetgeneric', 'HashSetGeneric')


class FieldCitation(FieldCitation_partial_part_1, Field, IFieldCodeTokenInfoProvider):
    __source_tag_argument_index: int = 0
    __format_language_id_switch: str = "\\l"
    __prefix_switch: str = "\\f"
    __suffix_switch: str = "\\s"
    __page_number_switch: str = "\\p"
    __volume_number_switch: str = "\\v"
    __suppress_author_switch: str = "\\n"
    __suppress_title_switch: str = "\\t"
    __suppress_year_switch: str = "\\y"
    __another_source_tag_switch: str = "\\m"
    __invalid_sources_error_message: str = "Invalid source specified."
    __missed_sources_error_message: str = "No source specified."
    __max_effective_switches_count: int = 10

    class Citation:
        def __init__(self, source: Source, repeatedAuthor: bool, nonUniqueLastName: bool) -> None:
            self.__source = source
            self.__repeated_author = repeatedAuthor
            self.__non_unique_last_name = nonUniqueLastName
            self.__prefix = None
            self.__suffix = None
            self.__volume_number = None
            self.__page_number = None
            self.__suppress_author = False
            self.__suppress_title = False
            self.__suppress_year = False

        @property
        def non_unique_last_name(self) -> bool:
            return self.__non_unique_last_name

        @property
        def page_number(self) -> str:
            return self.__page_number

        @page_number.setter
        def page_number(self, value: str) -> None:
            self.__page_number = value

        @property
        def prefix(self) -> str:
            return self.__prefix

        @prefix.setter
        def prefix(self, value: str) -> None:
            self.__prefix = value

        @property
        def repeated_author(self) -> bool:
            return self.__repeated_author

        @property
        def source(self) -> Source:
            return self.__source

        @property
        def suffix(self) -> str:
            return self.__suffix

        @suffix.setter
        def suffix(self, value: str) -> None:
            self.__suffix = value

        @property
        def suppress_author(self) -> bool:
            return self.__suppress_author

        @suppress_author.setter
        def suppress_author(self, value: bool) -> None:
            self.__suppress_author = value

        @property
        def suppress_title(self) -> bool:
            return self.__suppress_title

        @suppress_title.setter
        def suppress_title(self, value: bool) -> None:
            self.__suppress_title = value

        @property
        def suppress_year(self) -> bool:
            return self.__suppress_year

        @suppress_year.setter
        def suppress_year(self, value: bool) -> None:
            self.__suppress_year = value

        @property
        def volume_number(self) -> str:
            return self.__volume_number

        @volume_number.setter
        def volume_number(self, value: str) -> None:
            self.__volume_number = value

    @property
    def another_source_tag(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__another_source_tag_switch)

    @another_source_tag.setter
    def another_source_tag(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__another_source_tag_switch, value)

    @staticmethod
    def find_citation(sources: list[Source], sourceTag: str, repeatedAuthors: ISetGeneric[Person], nonUniqueLastNames: ISetGeneric[str]) -> 'FieldCitation.Citation':
        source = FieldCitation.get_first_source_by_tag(sources, sourceTag)
        if source is None:
            return None

        repeated_author = FieldCitation.is_repeated_author(source, repeatedAuthors)
        non_unique_last_name = FieldCitation.is_non_unique_last_name(source, nonUniqueLastNames)

        return FieldCitation.Citation(source, repeated_author, non_unique_last_name)

    @staticmethod
    def find_non_unique_last_names(sources: list[Source]) -> ISetGeneric[str]:
        all_last_names = {}
        for source in sources:
            for person in source.expand_persons():
                last = person.last
                if last not in all_last_names:
                    all_last_names[last] = HashSetGeneric()
                all_last_names[last].add(person)

        non_unique_last_names = HashSetGeneric()
        for key, value in all_last_names.items():
            if value.count > 1:
                non_unique_last_names.add(key)

        return non_unique_last_names

    @staticmethod
    def find_repeated_authors(sources: list[Source]) -> ISetGeneric[Person]:
        all_persons = HashSetGeneric()
        repeated_persons = HashSetGeneric()

        for source in sources:
            persons = source.expand_persons()

            for person in persons:
                if all_persons.contains(person):
                    repeated_persons.add(person)

            for person in persons:
                all_persons.add(person)

        return repeated_persons

    @property
    def format_language_id(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__format_language_id_switch)

    @format_language_id.setter
    def format_language_id(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__format_language_id_switch, value)

    @staticmethod
    def get_first_source_by_tag(sources: list[Source], sourceTag: str) -> Source:
        for source in sources:
            if source.tag == sourceTag:
                return source

        return None

    @staticmethod
    def is_non_unique_last_name(source: Source, nonUniqueLastNames: ISetGeneric[str]) -> bool:
        for person in source.expand_persons():
            if nonUniqueLastNames.contains(person.last):
                return True

        return False

    @staticmethod
    def is_repeated_author(source: Source, repeatedAuthors: ISetGeneric[Person]) -> bool:
        for person in source.expand_persons():
            if repeatedAuthors.contains(person):
                return True

        return False

    @property
    def page_number(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__page_number_switch)

    @page_number.setter
    def page_number(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__page_number_switch, value)

    @property
    def prefix(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__prefix_switch)

    @prefix.setter
    def prefix(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__prefix_switch, value)

    @property
    def suffix(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__suffix_switch)

    @suffix.setter
    def suffix(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__suffix_switch, value)

    @property
    def suppress_author(self) -> bool:
        return self.field_code_cache.has_switch(self.__suppress_author_switch)

    @suppress_author.setter
    def suppress_author(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__suppress_author_switch, value)

    @property
    def suppress_title(self) -> bool:
        return self.field_code_cache.has_switch(self.__suppress_title_switch)

    @suppress_title.setter
    def suppress_title(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__suppress_title_switch, value)

    @property
    def suppress_year(self) -> bool:
        return self.field_code_cache.has_switch(self.__suppress_year_switch)

    @suppress_year.setter
    def suppress_year(self, value: bool) -> None:
        self.field_code_cache.set_switch(self.__suppress_year_switch, value)

    @property
    def volume_number(self) -> str:
        return self.field_code_cache.get_switch_argument_as_string(self.__volume_number_switch)

    @volume_number.setter
    def volume_number(self, value: str) -> None:
        self.field_code_cache.set_switch(self.__volume_number_switch, value)