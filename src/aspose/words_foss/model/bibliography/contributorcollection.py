from __future__ import annotations

from typing import Iterator

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.bibliography.contributor import Contributor
    from aspose.words_foss.model.bibliography.contributortype import ContributorType
else:
    ContributorType = _lazy_import(globals(), 'ContributorType', 'aspose.words_foss.model.bibliography.contributortype', 'ContributorType')


class ContributorCollection:
    def __init__(self) -> None:
        self.__contributors: dict[ContributorType, Contributor] = {}

    @property
    def artist(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Artist)

    @artist.setter
    def artist(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Artist, value)

    @property
    def author(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Author)

    @author.setter
    def author(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Author, value)

    @property
    def book_author(self) -> Contributor:
        return self.try_get_contributor(ContributorType.BookAuthor)

    @book_author.setter
    def book_author(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.BookAuthor, value)

    def clone(self) -> ContributorCollection:
        lhs = ContributorCollection()
        for contributor_type in self.contributor_types:
            lhs.set_contributor(
                contributor_type,
                self.get_contributor(contributor_type).clone(),
            )
        return lhs

    @property
    def compiler(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Compiler)

    @compiler.setter
    def compiler(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Compiler, value)

    @property
    def composer(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Composer)

    @composer.setter
    def composer(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Composer, value)

    @property
    def conductor(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Conductor)

    @conductor.setter
    def conductor(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Conductor, value)

    @property
    def contributor_types(self) -> list[ContributorType]:
        return list(self.__contributors.keys())

    @property
    def counsel(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Counsel)

    @counsel.setter
    def counsel(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Counsel, value)

    @property
    def director(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Director)

    @director.setter
    def director(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Director, value)

    @property
    def editor(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Editor)

    @editor.setter
    def editor(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Editor, value)

    def get_contributor(self, type: ContributorType) -> Contributor:
        return self.__contributors[type]

    def get_enumerator(self) -> Iterator[Contributor]:
        return iter(self.__contributors.values())

    def __iter__(self) -> Iterator[Contributor]:
        return iter(self.get_enumerator())

    @property
    def interviewee(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Interviewee)

    @interviewee.setter
    def interviewee(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Interviewee, value)

    @property
    def interviewer(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Interviewer)

    @interviewer.setter
    def interviewer(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Interviewer, value)

    @property
    def inventor(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Inventor)

    @inventor.setter
    def inventor(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Inventor, value)

    @property
    def is_empty(self) -> bool:
        return len(self.__contributors) == 0

    @property
    def performer(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Performer)

    @performer.setter
    def performer(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Performer, value)

    @property
    def producer(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Producer)

    @producer.setter
    def producer(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Producer, value)

    def set_contributor(self, type: ContributorType, contributor: Contributor) -> None:
        if contributor is not None:
            self.__contributors[type] = contributor
        else:
            self.__contributors.pop(type, None)

    @property
    def translator(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Translator)

    @translator.setter
    def translator(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Translator, value)

    def try_get_contributor(self, type: ContributorType) -> Contributor:
        return self.__contributors.get(type)

    @property
    def writer(self) -> Contributor:
        return self.try_get_contributor(ContributorType.Writer)

    @writer.setter
    def writer(self, value: Contributor) -> None:
        self.set_contributor(ContributorType.Writer, value)