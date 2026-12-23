import math

from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback


class AddDivideCallback(IDmlThreeArgumentFormulaCallback):
    def calculate(self, x: float, y: float, z: float) -> float:
        s = x + y
        if z == 0.0:
            if s != s or s == 0.0:
                return math.nan
            return math.copysign(math.inf, s) * math.copysign(1.0, z)
        return s / z