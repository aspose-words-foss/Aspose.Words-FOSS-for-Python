from __future__ import annotations
from abc import ABC, abstractmethod

from aspose.words_foss.model.saving.ooxmlcompliancecore import OoxmlComplianceCore
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.document.warningsource import WarningSource
    from aspose.words_foss.model.document.warningtype import WarningType


class IDmlShapeWriterContext(ABC):

    @abstractmethod
    def add_hyperlink_relationship(self, dest: str) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def builder(self) -> "NrxXmlBuilder":
        from aspose.words_foss.rw.nrx.writer.nrxxmlbuilder import NrxXmlBuilder
        raise NotImplementedError

    @property
    @abstractmethod
    def compliance(self) -> OoxmlComplianceCore:
        raise NotImplementedError

    @abstractmethod
    def warn(self, warningType: WarningType, warningSource: WarningSource, description: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_image_bin_data(self, imageBytes: list[int]) -> str:
        raise NotImplementedError

    @abstractmethod
    def write_image_link(self, link: str) -> str:
        raise NotImplementedError