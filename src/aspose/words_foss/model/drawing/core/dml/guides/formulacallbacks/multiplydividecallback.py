import math

from aspose.words_foss.model.drawing.core.dml.guides.idmlthreeargumentformulacallback import IDmlThreeArgumentFormulaCallback


class MultiplyDivideCallback(IDmlThreeArgumentFormulaCallback):
    def calculate(self, x: float, y: float, z: float) -> float:
        product = x * y
        if z == 0.0:
            # IEEE division as C# double division gives it, without ZeroDivisionError.
            if math.isnan(product) or product == 0.0:
                return math.nan
            return math.copysign(math.inf, product) * math.copysign(1.0, z)
        return product / z