from abc import ABC, abstractmethod


class IDigest(ABC):
    @abstractmethod
    def block_update(self, input: list[int], inOff: int, length: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def do_final(self, output: list[int], outOff: int) -> int:
        raise NotImplementedError

    @abstractmethod
    def get_digest_size(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def reset(self) -> None:
        raise NotImplementedError