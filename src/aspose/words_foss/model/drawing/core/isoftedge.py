from abc import ABC, abstractmethod


class ISoftEdge(ABC):
    @property
    @abstractmethod
    def edge_radius(self) -> float:
        raise NotImplementedError

    @edge_radius.setter
    @abstractmethod
    def edge_radius(self, value: float) -> None:
        raise NotImplementedError

    @abstractmethod
    def remove_soft_edge(self) -> None:
        raise NotImplementedError