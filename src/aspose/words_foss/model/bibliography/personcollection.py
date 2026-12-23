from __future__ import annotations

from typing import Iterator, overload

from aspose.words_foss.model.bibliography.contributor import Contributor
from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.bibliography.person import Person
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    Person = _lazy_import(globals(), 'Person', 'aspose.words_foss.model.bibliography.person', 'Person')


class PersonCollection(Contributor):
    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, persons: list[Person], /) -> None: ...
    def __init__(self, *persons: list[Person] | Person) -> None:
        super().__init__()
        self.__persons: list[Person] = []
        for item in persons:
            if isinstance(item, Person):
                self.add(item)
            else:
                for person in item:
                    self.add(person)

    def add(self, person: Person) -> None:
        self.__persons.append(person)

    def clear(self) -> None:
        self.__persons.clear()

    def clone(self) -> Contributor:
        lhs = PersonCollection()
        for person in self.__persons:
            lhs.add(person.clone())
        return lhs

    def contains(self, person: Person) -> bool:
        return person in self.__persons

    @property
    def count(self) -> int:
        return len(self.__persons)

    def get_enumerator(self) -> Iterator[Person]:
        return iter(self.__persons)

    def __iter__(self) -> Iterator[Person]:
        return iter(self.get_enumerator())

    def remove(self, person: Person) -> bool:
        if person in self.__persons:
            self.__persons.remove(person)
            return True
        return False

    def remove_at(self, index: int) -> None:
        if not 0 <= index < len(self.__persons):
            raise ArgumentOutOfRangeException()
        del self.__persons[index]

    def __getitem__(self, index: int) -> Person:
        if not 0 <= index < len(self.__persons):
            raise ArgumentOutOfRangeException()
        return self.__persons[index]

    def __setitem__(self, index: int, value: Person) -> None:
        if not 0 <= index < len(self.__persons):
            raise ArgumentOutOfRangeException()
        self.__persons[index] = value


from inspect import getattr_static as _static

PersonCollection.__init__ = _api.keywords(_static(PersonCollection, '__init__'), False, [[], ['persons']])
