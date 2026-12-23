from abc import ABC, abstractmethod


class INrxStyleIdToIstd(ABC):
    @abstractmethod
    def add_style_id_to_istd_mapping(self, styleId: object, istd: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def resolve_style_id_to_istd(self, styleId: object, defaultIstd: int) -> int:
        raise NotImplementedError