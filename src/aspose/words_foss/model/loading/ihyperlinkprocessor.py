from abc import ABC, abstractmethod


class IHyperlinkProcessor(ABC):
    @abstractmethod
    def is_valid_hyperlink_href(self, href: str) -> bool:
        raise NotImplementedError

    @abstractmethod
    def map_bookmark_name(self, name: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def map_hyperlink_href(self, href: str) -> str:
        raise NotImplementedError