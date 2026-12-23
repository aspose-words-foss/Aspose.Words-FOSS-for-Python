from __future__ import annotations
from aspose.words_foss.model.validation.duplicatestyleremover_partial_part_1 import DuplicateStyleRemover_partial_part_1
from aspose.words_foss.model.validation.duplicatestyleremover_partial_part_2 import DuplicateStyleRemover_partial_part_2

from typing import TYPE_CHECKING

from aspose.words_foss.model.validation.istdvisitor import IstdVisitor

if TYPE_CHECKING:
    from aspose.words_foss.model.styles.style import Style


class DuplicateStyleRemover(DuplicateStyleRemover_partial_part_1, DuplicateStyleRemover_partial_part_2, IstdVisitor):
    def __init__(self) -> None:
        super().__init__()
        self.__replacing_style_map: dict[int, int] = {}
        self.__styles_to_remove: list[Style] = []