from abc import ABC, abstractmethod


class IFormatProvider(ABC):

    @abstractmethod
    def get_format(self, formatType):
        raise NotImplementedError
