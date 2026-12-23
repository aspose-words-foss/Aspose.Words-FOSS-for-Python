from abc import ABC, abstractmethod

from aspose.words_foss.rw.html.ielementprovider import IElementProvider


class IHtmlElementProvider(IElementProvider):
    @property
    @abstractmethod
    def contains_child_boxes(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def ends_with_implicit_box(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def has_only_one_child_element_with_optional_whitespace(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_element_contains_text(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_last_child_box(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def starts_with_implicit_box(self) -> bool:
        raise NotImplementedError