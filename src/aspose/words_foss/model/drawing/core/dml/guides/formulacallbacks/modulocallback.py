import math

from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback


class ModuloCallback(IDmlThreeArgumentFormulaCallback):
    def calculate(self, x: float, y: float, z: float) -> float:
        return math.sqrt(x * x + y * y + z * z)