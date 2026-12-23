from __future__ import annotations
from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from aspose.foundation.collections.auto.stringtoobjdictionary import StringToObjDictionary

if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.dmlextension import DmlExtension


class IDmlExtensionListSource(ABC):

    @property
    @abstractmethod
    def extensions(self) -> "StringToObjDictionary[DmlExtension]":
        raise NotImplementedError

    @extensions.setter
    @abstractmethod
    def extensions(self, value: "StringToObjDictionary[DmlExtension]") -> None:
        raise NotImplementedError