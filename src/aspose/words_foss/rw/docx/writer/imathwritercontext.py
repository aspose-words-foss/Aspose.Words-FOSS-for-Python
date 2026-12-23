from __future__ import annotations
from abc import ABC, abstractmethod

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.warningtype import WarningType


class IMathWriterContext(ABC):
    @property
    @abstractmethod
    def builder(self) -> NrxXmlBuilder:
        raise NotImplementedError

    @property
    @abstractmethod
    def compliance(self) -> OoxmlComplianceCore:
        raise NotImplementedError

    @abstractmethod
    def get_next_annotation_id(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_docx(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def warn(self, warningType: WarningType, description: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_run_pr(self, runPr: RunPr) -> None:
        raise NotImplementedError