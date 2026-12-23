from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.readers.dmlreaderbase import DmlReaderBase
from aspose.words_foss.rw.nrx.reader.inrxmathreader import INrxMathReader
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections import stackextension
    from aspose.words_foss.rw.nrx.reader import nrxmathreaderutil
    from aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties import DmlRunProperties
    from aspose.words_foss.model.drawing.core.dml.text.dmltextmath import DmlTextMath
    from aspose.words_foss.rw.dml.reader.dmltextshapereader import DmlTextShapeReader
    from aspose.words_foss.model.text.imathrunpr import IMathRunPr
    from aspose.words_foss.model.math.mathobject import MathObject
    from aspose.words_foss.model.math.mathobjectomathpara import MathObjectOMathPara
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.model.nrx.nrxxmlreader import NrxXmlReader
else:
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    nrxmathreaderutil = _lazy_import(globals(), 'nrxmathreaderutil', 'aspose.words_foss.rw.nrx.reader', 'nrxmathreaderutil')
    DmlRunProperties = _lazy_import(globals(), 'DmlRunProperties', 'aspose.words_foss.model.drawing.core.dml.text.dmlrunproperties', 'DmlRunProperties')
    DmlTextMath = _lazy_import(globals(), 'DmlTextMath', 'aspose.words_foss.model.drawing.core.dml.text.dmltextmath', 'DmlTextMath')
    DmlTextShapeReader = _lazy_import(globals(), 'DmlTextShapeReader', 'aspose.words_foss.rw.dml.reader.dmltextshapereader', 'DmlTextShapeReader')
    MathObjectOMathPara = _lazy_import(globals(), 'MathObjectOMathPara', 'aspose.words_foss.model.math.mathobjectomathpara', 'MathObjectOMathPara')


class DmlTextMathReader(DmlReaderBase, INrxMathReader):
    def __init__(self, reader: NrxDocumentReaderBase) -> None:
        super().__init__()
        self.__reader: NrxDocumentReaderBase = reader
        self.__math_stack: list[DmlTextMath] = []
        self.__root_math: DmlTextMath = None

    @overload
    def add_and_push_math_container(self, mathObject: MathObject, /) -> None: ...
    @overload
    def add_and_push_math_container(self, mathObject: MathObject, rPr: IMathRunPr, /) -> None: ...
    def add_and_push_math_container(self, mathObject: MathObject, rPr: IMathRunPr = ..., /) -> None:
        if rPr is ...:
            rPr = DmlRunProperties()
        math_element = DmlTextMath(mathObject, rPr)
        if self.current_math is None:
            self.__root_math = math_element
        else:
            self.current_math.add_element(math_element)
        self.__math_stack.append(math_element)

    def create_run_pr(self) -> IMathRunPr:
        return DmlRunProperties()

    @property
    def current_math(self) -> DmlTextMath:
        return stackextension.top(self.__math_stack)

    @property
    def document_reader(self) -> NrxDocumentReaderBase:
        return self.__reader

    def pop_math_container(self) -> None:
        self.__math_stack.pop()

    @staticmethod
    def read(reader: NrxDocumentReaderBase) -> DmlTextMath:
        math_reader = DmlTextMathReader(reader)
        math_reader.read_core()
        # Return empty MathObjectOMathPara if 'm' tag is empty.
        if math_reader.__root_math is None:
            root_element = DmlTextMath(MathObjectOMathPara())
        else:
            root_element = math_reader.__root_math
        root_element.is_root_element = True
        return root_element

    def read_core(self) -> None:
        while self.xml_reader.read_child("m"):
            local_name = self.xml_reader.local_name
            if local_name == "oMath":
                nrxmathreaderutil.read_o_math(self)
            elif local_name == "oMathPara":
                nrxmathreaderutil.read_o_math_para(self)
            else:
                self.warn_unexpected_and_ignore_element(self.xml_reader)

    def read_ctrl_pr(self, rPr: IMathRunPr) -> None:
        while self.xml_reader.read_child("ctrlPr"):
            if self.xml_reader.local_name == "rPr":
                DmlTextShapeReader.read_run_properties(rPr, self.document_reader)
            else:
                self.xml_reader.ignore_element()

    def read_inline_children(self) -> None:
        inline = DmlTextShapeReader.read_inline(self.document_reader)
        if inline is not None:
            self.current_math.add_element(inline)

    @property
    def xml_reader(self) -> NrxXmlReader:
        return self.__reader.xml_reader