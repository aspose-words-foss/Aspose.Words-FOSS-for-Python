from __future__ import annotations

import copy
from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.document.contactidentityprovider import ContactIdentityProvider
    from aspose.words_foss.model.document.personinternal import PersonInternal
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    PersonInternal = _lazy_import(globals(), 'PersonInternal', 'aspose.words_foss.model.document.personinternal', 'PersonInternal')


class PersonCollectionInternal:
    def __init__(self) -> None:
        self.__persons: list[PersonInternal] = []

    @overload
    def add(self, person: PersonInternal, /) -> None: ...
    @overload
    def add(self, author: str, provider: ContactIdentityProvider, userId: str, /) -> PersonInternal: ...
    def add(self, person: PersonInternal | str, provider: ContactIdentityProvider = ..., userId: str = ..., /) -> None | PersonInternal:
        if not isinstance(person, str):
            self.__persons.append(person)
            return None
        created = PersonInternal()
        created.author = person
        created.identity_provider = provider
        created.user_id = userId
        self.add(created)
        return created

    def clone(self) -> PersonCollectionInternal:
        lhs = copy.copy(self)
        lhs.__persons = []
        for person in self:
            lhs.add(person.clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__persons)

    def get_enumerator(self) -> Iterator[PersonInternal]:
        return iter(self.__persons)

    def __iter__(self):
        return iter(self.get_enumerator())

    def __getitem__(self, index: int) -> PersonInternal:
        if not 0 <= index < len(self.__persons):
            raise ArgumentOutOfRangeException()
        return self.__persons[index]