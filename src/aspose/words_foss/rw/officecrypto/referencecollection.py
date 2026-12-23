from __future__ import annotations
from typing import Iterator

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.officecrypto.ireferenceresolver import IReferenceResolver
    from aspose.words_foss.rw.officecrypto.reference import Reference


class ReferenceCollection:
    def __init__(self, resolver: IReferenceResolver) -> None:
        self.__reference_resolver: IReferenceResolver = resolver
        self.__items: list[Reference] = []

    def add(self, reference: Reference) -> None:
        self.__items.append(reference)
        reference.reference_resolver = self.__reference_resolver

    @property
    def count(self) -> int:
        return len(self.__items)

    def get_enumerator(self) -> Iterator[Reference]:
        return iter(self.__items)

    def __iter__(self) -> Iterator[Reference]:
        return iter(self.get_enumerator())