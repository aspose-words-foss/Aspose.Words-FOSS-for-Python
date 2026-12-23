from abc import ABC, abstractmethod


class IFieldReplaceListener(ABC):
    @abstractmethod
    def before_replace_with_result(self) -> None:
        raise NotImplementedError