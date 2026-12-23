from __future__ import annotations

from abc import ABC, abstractmethod

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.warningtype import WarningType


class INrxWriterContext(ABC):
    @property
    @abstractmethod
    def builder(self) -> NrxXmlBuilder:
        raise NotImplementedError

    @property
    @abstractmethod
    def compliance(self) -> OoxmlComplianceCore:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_paragraph_list_label_font_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def current_paragraph_list_label_string(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def document(self) -> DocumentBase:
        raise NotImplementedError

    @abstractmethod
    def get_next_annotation_id(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_style_id(self, istd: int) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_docx(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def warn(self, warningType: WarningType, description: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_footnote_pr(self, attrs: AttrCollection, writeSeparators: bool) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_header_footer(self, headerFooter: HeaderFooter) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_w_14_attributes(self, writer: INrxWriterContext, runPr: RunPr) -> None:
        raise NotImplementedError