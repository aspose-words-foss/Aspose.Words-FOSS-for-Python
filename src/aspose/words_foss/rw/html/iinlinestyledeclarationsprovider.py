from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection


class IInlineStyleDeclarationsProvider(ABC):
    @property
    @abstractmethod
    def inline_style(self) -> CssDeclarationCollection:
        raise NotImplementedError