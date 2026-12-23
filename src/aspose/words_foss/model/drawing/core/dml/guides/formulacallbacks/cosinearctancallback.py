import math

from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback


class CosineArcTanCallback(IDmlThreeArgumentFormulaCallback):
    def calculate(self, x: float, y: float, z: float) -> float:
        return x * math.cos(math.atan2(z, y))