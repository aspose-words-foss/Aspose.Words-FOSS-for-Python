from abc import ABC, abstractmethod


class IFileFontData(ABC):
    @property
    @abstractmethod
    def file_name(self) -> str:
        raise NotImplementedError