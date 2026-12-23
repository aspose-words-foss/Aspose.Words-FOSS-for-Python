from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.nodes.fieldend import FieldEnd
    from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
    from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart


class IMergeFieldSurrogate(ABC):
    @abstractmethod
    def can_work_as_merge_field(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def end(self) -> FieldEnd:
        raise NotImplementedError

    @abstractmethod
    def get_merge_field_name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def is_merge_value_required(self) -> bool:
        raise NotImplementedError

    @property
    @abstractmethod
    def separator(self) -> FieldSeparator:
        raise NotImplementedError

    @property
    @abstractmethod
    def start(self) -> FieldStart:
        raise NotImplementedError