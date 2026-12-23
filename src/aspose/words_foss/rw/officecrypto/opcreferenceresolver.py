from __future__ import annotations
from aspose.words_foss.rw.officecrypto.ireferenceresolver import IReferenceResolver
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.foundation.opcpackaging.opcpackagebase import OpcPackageBase
    from dotnet.encoding import MemoryStream
    from aspose.words_foss.rw.officecrypto.reference import Reference


class OpcReferenceResolver(IReferenceResolver):
    def __init__(self, package: OpcPackageBase) -> None:
        self.__package: OpcPackageBase = package

    def resolve(self, reference: Reference) -> MemoryStream:
        return self.__package.parts[reference.name].get_as_memory_stream()