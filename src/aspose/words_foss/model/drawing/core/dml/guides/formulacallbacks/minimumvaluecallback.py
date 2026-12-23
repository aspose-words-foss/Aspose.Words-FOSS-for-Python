from aspose.words_foss.model.drawing.core.dml.guides.idmltwoargumentformulacallback import IDmlTwoArgumentFormulaCallback


class MinimumValueCallback(IDmlTwoArgumentFormulaCallback):
    def calculate(self, x: float, y: float) -> float:
        return x if x < y else y