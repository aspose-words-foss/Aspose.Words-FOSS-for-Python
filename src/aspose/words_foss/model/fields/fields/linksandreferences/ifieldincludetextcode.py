from abc import ABC, abstractmethod


class IFieldIncludeTextCode(ABC):
    @property
    @abstractmethod
    def bookmark_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def lock_fields(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def namespace_mappings(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def source_full_name(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def source_full_name_argument_index(self) -> int:
        raise NotImplementedError

    @property
    @abstractmethod
    def text_converter(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def x_path(self) -> str:
        raise NotImplementedError

    @property
    @abstractmethod
    def xsl_transformation(self) -> str:
        raise NotImplementedError