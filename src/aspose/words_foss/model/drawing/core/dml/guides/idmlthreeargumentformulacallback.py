from abc import ABC, abstractmethod


class IDmlThreeArgumentFormulaCallback(ABC):
    @abstractmethod
    def calculate(self, x: float, y: float, z: float) -> float:
        raise NotImplementedError