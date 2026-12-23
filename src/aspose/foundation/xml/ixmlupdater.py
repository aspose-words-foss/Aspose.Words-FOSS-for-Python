from abc import ABC, abstractmethod


class IXmlUpdater(ABC):
    @abstractmethod
    def replace_namespace(self, namespaceUrl: str) -> str:
        raise NotImplementedError