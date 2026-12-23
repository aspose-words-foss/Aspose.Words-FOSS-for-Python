from abc import ABC, abstractmethod


class IDmlOneArgumentFormulaCallback(ABC):
    @abstractmethod
    def calculate(self, x: float) -> float:
        raise NotImplementedError