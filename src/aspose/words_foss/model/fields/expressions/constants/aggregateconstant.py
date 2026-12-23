from __future__ import annotations
from typing import TYPE_CHECKING

from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection


class AggregateConstant(Constant):
    def __init__(self) -> None:
        super().__init__()
        from aspose.words_foss.model.fields.expressions.constants.constantcollection import ConstantCollection
        self.__values = ConstantCollection()

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.Aggregate

    @property
    def values(self) -> 'ConstantCollection':
        return self.__values