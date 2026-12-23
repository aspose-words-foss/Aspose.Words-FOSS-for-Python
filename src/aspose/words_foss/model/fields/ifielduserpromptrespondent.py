from abc import ABC, abstractmethod


class IFieldUserPromptRespondent(ABC):
    @abstractmethod
    def respond(self, promptText: str, defaultResponse: str) -> str:
        raise NotImplementedError