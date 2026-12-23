from aspose.words_foss.model.drawing.core.dml.guides.idmloneargumentformulacallback import IDmlOneArgumentFormulaCallback


class AbsoluteValueCallback(IDmlOneArgumentFormulaCallback):
    def calculate(self, x: float) -> float:
        if x < 0:
            return -1.0 * x
        else:
            return x