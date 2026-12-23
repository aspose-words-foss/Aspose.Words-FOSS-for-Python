from __future__ import annotations
from abc import ABC, abstractmethod

from aspose.words_foss.model.document.document import Document
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constant import Constant
    from aspose.words_foss.model.fields.fieldcode.ifieldcode import IFieldCode


class IFieldInfoResultProvider(ABC):
    @abstractmethod
    def get_result(self, document: Document, fieldCode: IFieldCode) -> Constant:
        raise NotImplementedError