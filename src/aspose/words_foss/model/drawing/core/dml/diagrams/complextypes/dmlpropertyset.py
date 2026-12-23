from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmllayoutvariablepropertyset import DmlLayoutVariablePropertySet
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetpr import DmlPropertySetPr
    from aspose.words_foss.model.drawing.core.dml.styles.dmlshapestyle import DmlShapeStyle
else:
    DmlPropertySetPr = _lazy_import(globals(), 'DmlPropertySetPr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetpr', 'DmlPropertySetPr')


class DmlPropertySet:

    def __init__(self) -> None:
        self.__layout_variable_property_set: DmlLayoutVariablePropertySet = None
        self.__style: DmlShapeStyle = None
        self.__pr_set: DmlPropertySetPr = DmlPropertySetPr()

    @property
    def layout_variable_property_set(self) -> DmlLayoutVariablePropertySet:
        return self.__layout_variable_property_set

    @layout_variable_property_set.setter
    def layout_variable_property_set(self, value: DmlLayoutVariablePropertySet) -> None:
        self.__layout_variable_property_set = value

    @property
    def pr_set(self) -> DmlPropertySetPr:
        return self.__pr_set

    @property
    def style(self) -> DmlShapeStyle:
        return self.__style

    @style.setter
    def style(self, value: DmlShapeStyle) -> None:
        self.__style = value