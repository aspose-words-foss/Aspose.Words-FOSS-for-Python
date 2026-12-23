import typing
from abc import ABC, abstractmethod


class IBibliographyStylesProvider(ABC):
    @abstractmethod
    def get_style(self, styleFileName: str) -> typing.IO[bytes]:
        raise NotImplementedError