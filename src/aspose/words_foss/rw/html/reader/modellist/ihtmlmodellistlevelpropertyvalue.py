from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.reader.modellist.htmlmodellistlevel import HtmlModelListLevel


class IHtmlModelListLevelPropertyValue(ABC):
    @abstractmethod
    def can_modify_list_level(self, modelListLevel: HtmlModelListLevel) -> bool:
        raise NotImplementedError

    @abstractmethod
    def modify_list_level(self, modelListLevel: HtmlModelListLevel) -> None:
        raise NotImplementedError