from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr

if TYPE_CHECKING:
    from aspose.words_foss.model.math.mathobject import MathObject
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader


class INrxMathReader(ABC):
    @overload
    def add_and_push_math_container(self, mathObject: "MathObject", /) -> None: ...
    @overload
    def add_and_push_math_container(self, mathObject: "MathObject", rPr: IMathRunPr, /) -> None: ...
    @abstractmethod
    def add_and_push_math_container(self, mathObject: "MathObject", rPr: IMathRunPr = ..., /) -> None:
        raise NotImplementedError

    @abstractmethod
    def create_run_pr(self) -> IMathRunPr:
        raise NotImplementedError

    @property
    @abstractmethod
    def document_reader(self) -> "NrxDocumentReaderBase":
        raise NotImplementedError

    @abstractmethod
    def pop_math_container(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_ctrl_pr(self, rPr: IMathRunPr) -> None:
        raise NotImplementedError

    @abstractmethod
    def read_inline_children(self) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def xml_reader(self) -> "NrxXmlReader":
        raise NotImplementedError