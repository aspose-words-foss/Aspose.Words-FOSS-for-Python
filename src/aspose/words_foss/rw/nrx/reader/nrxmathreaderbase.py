from __future__ import annotations
from typing import overload

from aspose.words_foss.rw.nrx.reader.inrxmathreader import INrxMathReader
from aspose.words_foss.model.nodes.nodetype import NodeType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.model.math.mathobject import MathObject
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxinlinereaderbase import NrxInlineReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxrunprreaderbase import NrxRunPrReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
    from aspose.words_foss.model.math.officemath import OfficeMath
    from aspose.words_foss.model.text.runpr import RunPr
else:
    OfficeMath = _lazy_import(globals(), 'OfficeMath', 'aspose.words_foss.model.math.officemath', 'OfficeMath')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class NrxMathReaderBase(INrxMathReader):
    def __init__(self, reader: NrxDocumentReaderBase, runPrReader: NrxRunPrReaderBase, inlineReader: NrxInlineReaderBase) -> None:
        self.__reader: NrxDocumentReaderBase = reader
        self.__run_pr_reader: NrxRunPrReaderBase = runPrReader
        self.__inline_reader: NrxInlineReaderBase = inlineReader

    @overload
    def add_and_push_math_container(self, mathObject: MathObject, /) -> None: ...

    @overload
    def add_and_push_math_container(self, mathObject: MathObject, rPr: IMathRunPr, /) -> None: ...

    def add_and_push_math_container(self, mathObject: MathObject, rPr: IMathRunPr = ..., /) -> None:
        if rPr is ...:
            self.document_reader.add_and_push_container(
                OfficeMath(self.document_reader.document, mathObject))
        else:
            run_pr = rPr if isinstance(rPr, RunPr) else None
            if run_pr is not None:
                node = OfficeMath(self.document_reader.document, mathObject, run_pr)
                self.document_reader.add_and_push_container(node)
                self.document_reader.StoryRevisionStack.apply(run_pr, node)

    def create_run_pr(self) -> IMathRunPr:
        return RunPr()

    @property
    def document_reader(self) -> NrxDocumentReaderBase:
        return self.__reader

    def pop_math_container(self) -> None:
        self.document_reader.pop_container(NodeType.OfficeMath)

    def read_ctrl_pr(self, rPr: IMathRunPr) -> None:
        while self.xml_reader.read_child("ctrlPr"):
            local_name = self.xml_reader.local_name
            if local_name == "rPr":
                self.__run_pr_reader.read(self.document_reader, rPr)
            elif local_name in ("annotation", "content"):
                # WORDSNET-12224 Ignore 'annotation' elements while read EquationXML.
                pass
            else:
                if not self.read_format_specific_attribute(local_name, rPr):
                    self.xml_reader.ignore_element()

    def read_format_specific_attribute(self, attrName: str, rPr: IMathRunPr) -> bool:
        raise NotImplementedError

    def read_inline_children(self) -> None:
        self.__inline_reader.read_child(self.document_reader)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__reader.xml_reader