from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.words_foss.model.themes.theme import Theme


class IDefaultThemeProvider(ABC):
    @abstractmethod
    def get_default_theme(self) -> "Theme":
        raise NotImplementedError