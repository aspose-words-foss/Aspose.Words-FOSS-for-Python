import datetime
import typing
from abc import ABC, abstractmethod
from typing import overload


class IAnyXmlBuilder(ABC):
    @abstractmethod
    def end_document(self) -> None:
        raise NotImplementedError

    @overload
    def end_element(self) -> None: ...
    @overload
    def end_element(self, elementName: str, /) -> None: ...
    @abstractmethod
    def end_element(self, elementName: str = ..., /) -> None:
        raise NotImplementedError

    @overload
    def full_end_element(self) -> None: ...
    @overload
    def full_end_element(self, elementName: str, /) -> None: ...
    @abstractmethod
    def full_end_element(self, elementName: str = ..., /) -> None:
        raise NotImplementedError

    @abstractmethod
    def start_document(self, rootElementName: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def start_element(self, elementName: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_attribute_string(self, name: str, value: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_attribute_string_if_not_default(self, name: str, value: str, defaultValue: str) -> None:
        raise NotImplementedError

    @overload
    def write_base_64(self, stream: typing.IO[bytes], /) -> None: ...
    @overload
    def write_base_64(self, buffer: list[int], index: int, count: int, /) -> None: ...
    @abstractmethod
    def write_base_64(self, stream: typing.IO[bytes] | list[int], index: int = ..., count: int = ..., /) -> None:
        raise NotImplementedError

    @overload
    def write_element(self, elementName: str, value: str, /) -> None: ...
    @overload
    def write_element(self, elementName: str, value: int, /) -> None: ...
    @abstractmethod
    def write_element(self, elementName: str, value: str | int, /) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_empty_element(self, elementName: str) -> None:
        raise NotImplementedError

    @overload
    def write_optional_element(self, elementName: str, value: str, /) -> None: ...
    @overload
    def write_optional_element(self, elementName: str, value: datetime.datetime, /) -> None: ...
    @abstractmethod
    def write_optional_element(self, elementName: str, value: str | datetime.datetime, /) -> None:
        raise NotImplementedError

    @overload
    def write_raw(self, text: str, /) -> None: ...
    @overload
    def write_raw(self, text: str, indentLinesIfFormattingEnabled: bool, /) -> None: ...
    @abstractmethod
    def write_raw(self, text: str, indentLinesIfFormattingEnabled: bool = ..., /) -> None:
        raise NotImplementedError

    @abstractmethod
    def write_string(self, value: str) -> None:
        raise NotImplementedError