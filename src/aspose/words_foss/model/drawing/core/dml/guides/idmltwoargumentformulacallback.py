from abc import ABC, abstractmethod


class IDmlTwoArgumentFormulaCallback(ABC):
    @abstractmethod
    def calculate(self, x: float, y: float) -> float:
        raise NotImplementedError