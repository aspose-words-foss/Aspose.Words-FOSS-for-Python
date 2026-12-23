import math

from aspose.words_foss.model.drawing.core.dml.guides.idmloneargumentformulacallback import IDmlOneArgumentFormulaCallback


class SquareRootCallback(IDmlOneArgumentFormulaCallback):
    def calculate(self, x: float) -> float:
        # According to MS-OI29500: Microsoft Office Implementation Information for ISO/IEC-29500 Standard Compliance
        return math.sqrt(abs(x))