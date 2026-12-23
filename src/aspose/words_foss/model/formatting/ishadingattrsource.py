from abc import ABC, abstractmethod


class IShadingAttrSource(ABC):
    @abstractmethod
    def fetch_inherited_shading_attr(self, key: int) -> object:
        raise NotImplementedError