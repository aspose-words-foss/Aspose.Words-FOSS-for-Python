from abc import ABC, abstractmethod


class IFieldAutoTextCode(ABC):
    @property
    @abstractmethod
    def entry_name(self) -> str:
        raise NotImplementedError