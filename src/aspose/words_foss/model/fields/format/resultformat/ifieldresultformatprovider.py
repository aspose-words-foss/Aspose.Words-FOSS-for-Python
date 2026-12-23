from __future__ import annotations
from abc import ABC, abstractmethod

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.format.resultformat.ifieldresultformatapplier import IFieldResultFormatApplier
    from aspose.words_foss.model.text.inline import Inline


class IFieldResultFormatProvider(ABC):
    @abstractmethod
    def get_format_applier(self) -> IFieldResultFormatApplier:
        raise NotImplementedError

    @abstractmethod
    def get_source_node(self) -> Inline:
        raise NotImplementedError