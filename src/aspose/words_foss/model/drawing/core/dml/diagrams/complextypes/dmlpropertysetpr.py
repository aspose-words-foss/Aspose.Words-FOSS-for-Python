from __future__ import annotations
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.drawing.core.dml.diagrams.simpletypes.dmlmodelid import DmlModelId
    from aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetattr import DmlPropertySetAttr
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')
    DmlPropertySetAttr = _lazy_import(globals(), 'DmlPropertySetAttr', 'aspose.words_foss.model.drawing.core.dml.diagrams.complextypes.dmlpropertysetattr', 'DmlPropertySetAttr')


class DmlPropertySetPr:
    def __init__(self) -> None:
        self.__pr_set: IntToObjDictionary[object] = IntToObjDictionary()

    def get_property(self, attr: DmlPropertySetAttr) -> object:
        return self.__pr_set[int(attr)]

    @property
    def pres_assoc_id(self) -> DmlModelId:
        if not self.__pr_set.contains_key(int(DmlPropertySetAttr.PresAssocId)):
            return None
        return self.__pr_set[int(DmlPropertySetAttr.PresAssocId)]

    @property
    def pres_name(self) -> str:
        if not self.__pr_set.contains_key(int(DmlPropertySetAttr.PresName)):
            return None
        return self.__pr_set[int(DmlPropertySetAttr.PresName)]

    def set_property(self, attr: DmlPropertySetAttr, value: object) -> None:
        self.__pr_set[int(attr)] = value