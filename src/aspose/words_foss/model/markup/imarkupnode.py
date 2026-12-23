from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.markup.markuplevel import MarkupLevel


class IMarkupNode(ABC):
    @property
    @abstractmethod
    def level_i_markup_node(self) -> MarkupLevel:
        raise NotImplementedError