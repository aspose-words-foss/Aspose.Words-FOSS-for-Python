from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.text.runpr import RunPr


class NrxRunPrReaderBase(ABC):
    @abstractmethod
    def read(self, reader: "NrxDocumentReaderBase", runPr: "RunPr") -> None:
        raise NotImplementedError

    @abstractmethod
    def read_child(self, reader: "NrxDocumentReaderBase", runPr: "RunPr", resiliency: bool) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_fonts(self, xmlReader: "NrxXmlReader", runPr: "RunPr") -> None:
        raise NotImplementedError