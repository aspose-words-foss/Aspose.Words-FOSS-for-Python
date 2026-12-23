from __future__ import annotations
from typing import overload

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.guides.dmloneargumentformula import DmlOneArgumentFormula
    from aspose.words_foss.model.drawing.shapebase import ShapeBase
    from aspose.words_foss.rw.vml import vmlutil
else:
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    vmlutil = _lazy_import(globals(), 'vmlutil', 'aspose.words_foss.rw.vml', 'vmlutil')


class Adjustment:
    @overload
    def __init__(self, name: str, value: int, formula: DmlOneArgumentFormula, shape: ShapeBase, /) -> None: ...
    @overload
    def __init__(self, index: int, value: int, shape: ShapeBase, /) -> None: ...
    def __init__(self, name: str | int, value: int, formula: DmlOneArgumentFormula | ShapeBase, shape: ShapeBase = ..., /) -> None:
        if shape is ...:
            # internal Adjustment(int index, int value, ShapeBase shape)
            index = name
            self.__index = index
            self.__name = f"adj{index}"
            self.__value = value
            self.__formula = None
            self.__shape = formula
        else:
            # internal Adjustment(string name, int value, DmlOneArgumentFormula formula, ShapeBase shape)
            self.__index = 0
            self.__name = name
            self.__value = value
            self.__formula = formula
            self.__shape = shape

    @property
    def name(self) -> str:
        return self.__name

    @property
    def value(self) -> int:
        return self.__value

    @value.setter
    def value(self, value: int) -> None:
        if self.__value == value:
            return

        self.__value = value

        if self.__shape.is_dml_shape:
            self.__formula.source = f"val {value}"
            self.__formula.x = formatterpal.int_to_str(value)
        else:
            adjust_key = vmlutil.get_adjust_key(self.__index)
            self.__shape.shape_pr[adjust_key] = value


from inspect import getattr_static as _static

Adjustment.__init__ = _api.keywords(_static(Adjustment, '__init__'), False, [['name', 'value', 'formula', 'shape'], ['index', 'value', 'shape']])
