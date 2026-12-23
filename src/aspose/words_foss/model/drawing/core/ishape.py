from abc import ABC, abstractmethod


class IShape(ABC):
    @property
    @abstractmethod
    def z_order_i_shape(self) -> int:
        raise NotImplementedError

    @z_order_i_shape.setter
    @abstractmethod
    def z_order_i_shape(self, value: int) -> None:
        raise NotImplementedError