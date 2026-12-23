from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback


class IfElseCallback(IDmlThreeArgumentFormulaCallback):
    def calculate(self, x: float, y: float, z: float) -> float:
        return y if x > 0 else z