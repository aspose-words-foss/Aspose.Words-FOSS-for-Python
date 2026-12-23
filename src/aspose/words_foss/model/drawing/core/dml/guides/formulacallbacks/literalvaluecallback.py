from aspose.words_foss.model.drawing.core.dml.guides.idmloneargumentformulacallback import IDmlOneArgumentFormulaCallback


class LiteralValueCallback(IDmlOneArgumentFormulaCallback):
    def calculate(self, x: float) -> float:
        return x