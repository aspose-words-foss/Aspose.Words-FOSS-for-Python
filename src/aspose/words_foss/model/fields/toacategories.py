from __future__ import annotations

from aspose.words_foss import _public_api as _api  # integrate_port public_api
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
else:
    IntToObjDictionary = _lazy_import(globals(), 'IntToObjDictionary', 'aspose.foundation.collections.auto.inttoobjdictionary', 'IntToObjDictionary')


class ToaCategories:
    __default_categories = None

    def __init__(self) -> None:
        self.__category_names: IntToObjDictionary[str] = IntToObjDictionary()
        self.__category_names[1] = "Cases"
        self.__category_names[2] = "Statutes"
        self.__category_names[3] = "Other Authorities"
        self.__category_names[4] = "Rules"
        self.__category_names[5] = "Treatises"
        self.__category_names[6] = "Regulations"
        self.__category_names[7] = "Constitutional Provisions"

    @classmethod
    def _static_init(cls) -> None:
        ToaCategories.__default_categories = ToaCategories()

    @staticmethod
    def default_categories() -> ToaCategories:
        return ToaCategories.__default_categories

    def __getitem__(self, number: int) -> str:
        category_name = self.__category_names[number]
        return category_name if category_name is not None else str(number)

    def __setitem__(self, number: int, value: str) -> None:
        self.__category_names[number] = value

    default_categories = _api.static_property(default_categories)


ToaCategories._static_init()
