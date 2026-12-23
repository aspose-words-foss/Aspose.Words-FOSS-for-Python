from abc import ABC, abstractmethod


class INodeWithAnnotationId(ABC):
    @property
    @abstractmethod
    def id_internal(self) -> int:
        raise NotImplementedError

    @id_internal.setter
    @abstractmethod
    def id_internal(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def parent_id_internal(self) -> int:
        raise NotImplementedError

    @parent_id_internal.setter
    @abstractmethod
    def parent_id_internal(self, value: int) -> None:
        raise NotImplementedError