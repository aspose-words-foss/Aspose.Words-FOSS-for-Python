from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode

if TYPE_CHECKING:
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase


class NrxStoryReaderBase(ABC):
    @abstractmethod
    def read(self, reader: "NrxDocumentReaderBase", story: CompositeNode) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_child(self, reader: "NrxDocumentReaderBase") -> None:
        raise NotImplementedError

    @abstractmethod
    def read_children(self, reader: "NrxDocumentReaderBase") -> None:
        raise NotImplementedError