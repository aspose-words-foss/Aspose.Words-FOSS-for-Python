from __future__ import annotations
import typing
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.ishapeattrsource import IShapeAttrSource

if typing.TYPE_CHECKING:
    from aspose.words_foss.model.drawing.ole.core.oleobject import OleObject


class IEmbeddedObject(ABC):
    @property
    @abstractmethod
    def clsid_internal(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_extension_for_user(self, progId: str) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_file_name_for_user(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def get_ole_object(self) -> "OleObject":
        raise NotImplementedError

    @property
    @abstractmethod
    def id(self) -> int:
        raise NotImplementedError

    @id.setter
    @abstractmethod
    def id(self, value: int) -> None:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_empty(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def is_forms_2_ole_control_internal(self) -> bool:
        raise NotImplementedError

    @abstractmethod
    def save_for_user(self, stream: typing.IO[bytes], attrSource: IShapeAttrSource) -> None:
        raise NotImplementedError