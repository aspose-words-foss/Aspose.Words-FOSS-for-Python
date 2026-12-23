from abc import ABC, abstractmethod


class IFieldWithCalendar(ABC):
    @property
    @abstractmethod
    def use_lunar_calendar(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def use_saka_era_calendar(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def use_um_al_qura_calendar(self) -> bool:
        raise NotImplementedError