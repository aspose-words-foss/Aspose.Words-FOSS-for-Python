from __future__ import annotations

from aspose.words_foss.model.fields.expressions.constants.constant import Constant
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.fields.expressions.constants.constanttype import ConstantType
else:
    ConstantType = _lazy_import(globals(), 'ConstantType', 'aspose.words_foss.model.fields.expressions.constants.constanttype', 'ConstantType')


class NullCellReference(Constant):
    Instance: NullCellReference

    def __init__(self) -> None:
        super().__init__()

    @property
    def constant_type(self) -> ConstantType:
        return ConstantType.NullCellReference


NullCellReference.Instance = NullCellReference()