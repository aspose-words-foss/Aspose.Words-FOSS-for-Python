from abc import ABC, abstractmethod


class IRandomGenerator(ABC):
    @abstractmethod
    def add_seed_material(self, seed: list[int]) -> None:
        raise NotImplementedError

    @abstractmethod
    def next_bytes(self, bytes: list[int]) -> None:
        raise NotImplementedError