from abc import ABC, abstractmethod


class IFieldCode(ABC):
    @abstractmethod
    def get_argument_as_string(self, authorNameArgumentIndex: int) -> str:
        raise NotImplementedError

    @abstractmethod
    def has_switch(self, switchName: str) -> bool:
        raise NotImplementedError