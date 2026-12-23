from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.markuplanguage.writer.subsidiarycontentpart import SubsidiaryContentPart


class SubsidiaryContentPartCollector:
    def __init__(self) -> None:
        self.__parts: list[SubsidiaryContentPart] = []

    def add_part(self, part: SubsidiaryContentPart) -> None:
        self.__parts.append(part)

    @property
    def parts(self) -> list[SubsidiaryContentPart]:
        return self.__parts