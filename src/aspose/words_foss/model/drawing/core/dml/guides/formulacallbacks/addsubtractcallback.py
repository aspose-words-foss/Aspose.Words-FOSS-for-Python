from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback


class AddSubtractCallback(IDmlThreeArgumentFormulaCallback):
    def calculate(self, x: float, y: float, z: float) -> float:
        return (x + y) - z