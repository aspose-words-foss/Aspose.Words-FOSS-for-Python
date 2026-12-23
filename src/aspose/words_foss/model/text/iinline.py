from __future__ import annotations
from typing import TYPE_CHECKING
from abc import abstractmethod

from aspose.words_foss.model.formatting.irunattrsource import IRunAttrSource
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.runprexpandflags import RunPrExpandFlags

if TYPE_CHECKING:
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.text.paragraph import Paragraph
    from aspose.words_foss.model.text.runpr import RunPr


class IInline(IRunAttrSource):
    @property
    @abstractmethod
    def document_i_inline(self) -> "DocumentBase":
        raise NotImplementedError

    @abstractmethod
    def get_expanded_run_pr_i_inline(self, flags: RunPrExpandFlags) -> "RunPr":
        raise NotImplementedError

    @property
    @abstractmethod
    def parent_paragraph_i_inline(self) -> "Paragraph":
        raise NotImplementedError

    @property
    @abstractmethod
    def run_pr_i_inline(self) -> "RunPr":
        raise NotImplementedError

    @run_pr_i_inline.setter
    @abstractmethod
    def run_pr_i_inline(self, value: "RunPr") -> None:
        raise NotImplementedError