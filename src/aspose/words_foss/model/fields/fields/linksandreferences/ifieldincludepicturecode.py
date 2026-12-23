from abc import ABC, abstractmethod


class IFieldIncludePictureCode(ABC):
    @property
    @abstractmethod
    def is_linked(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def source_full_name(self) -> str:
        raise NotImplementedError