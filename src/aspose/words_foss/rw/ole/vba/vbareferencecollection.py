from __future__ import annotations
from typing import Iterator

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.rw.ole.vba.vbaproject import VbaProject
    from aspose.words_foss.rw.ole.vba.vbareference import VbaReference
else:
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class VbaReferenceCollection:
    def __init__(self, vbaProject: VbaProject) -> None:
        self.__references: list[VbaReference] = []
        self.__vba_project: VbaProject = vbaProject

    def add(self, vbaReference: VbaReference) -> None:
        self.__references.append(vbaReference)

    def clone(self) -> "VbaReferenceCollection":
        lhs = VbaReferenceCollection(self.__vba_project)
        for reference in self.__references:
            lhs.add(reference.clone())
        return lhs

    @property
    def count(self) -> int:
        return len(self.__references)

    def get_enumerator(self) -> Iterator[VbaReference]:
        return iter(self.__references)

    def __iter__(self) -> Iterator[VbaReference]:
        return iter(self.get_enumerator())

    def remove(self, item: VbaReference) -> None:
        if item in self.__references:
            self.__references.remove(item)
        self.__vba_project.mark_modified()

    def remove_at(self, index: int) -> None:
        if not (0 <= index < len(self.__references)):
            raise ArgumentOutOfRangeException()
        del self.__references[index]
        self.__vba_project.mark_modified()

    def __getitem__(self, index: int) -> VbaReference:
        if not (0 <= index < len(self.__references)):
            raise ArgumentOutOfRangeException()
        return self.__references[index]


from inspect import getattr_static as _static

VbaReferenceCollection.__init__ = _api.keywords(_static(VbaReferenceCollection, '__init__'), False, [['vbaProject']])
