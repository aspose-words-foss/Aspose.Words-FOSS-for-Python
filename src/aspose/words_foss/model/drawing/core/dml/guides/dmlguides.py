from __future__ import annotations

from typing import overload

from aspose.words_foss.model.drawing.core.dml.guides.idmlguidevalueprovider import IDmlGuideValueProvider
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import arrayutil
    from aspose.foundation.collections.auto.objtodoubledictionary import ObjToDoubleDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguide import DmlGuide
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguidefactory import DmlGuideFactory
    from dotnet.exceptions import ArgumentOutOfRangeException
    from aspose.words_foss.model.drawing.core.dml.guides.idmlguidefactory import IDmlGuideFactory
else:
    arrayutil = _lazy_import(globals(), 'arrayutil', 'aspose.foundation.base', 'arrayutil')
    ObjToDoubleDictionary = _lazy_import(globals(), 'ObjToDoubleDictionary', 'aspose.foundation.collections.auto.objtodoubledictionary', 'ObjToDoubleDictionary')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    DmlGuideFactory = _lazy_import(globals(), 'DmlGuideFactory', 'aspose.words_foss.model.drawing.core.dml.guides.dmlguidefactory', 'DmlGuideFactory')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')


class DmlGuides(IDmlGuideValueProvider):
    def __init__(self) -> None:
        self.__adjustable_values: list[DmlGuide] = []
        self.__common_guides: list[DmlGuide] = None
        self.__guide_factory: IDmlGuideFactory = DmlGuideFactory()
        self.__guide_name_to_value: ObjToDoubleDictionary[str] = ObjToDoubleDictionary()
        self.__guides: list[DmlGuide] = []

    @overload
    def add_adjustable_value(self, name: str, formula: str, isPreset: bool, /) -> None: ...

    @overload
    def add_adjustable_value(self, name: str, value: float, /) -> None: ...

    def add_adjustable_value(self, name: str, formula: str | float, isPreset: bool = ..., /) -> None:
        if isPreset is ...:
            self.add_adjustable_value(name, f"val {formatterpal.double_to_str(formula)}", False)
            return
        guide = self.guide_factory.create_guide(formula, name, isPreset)
        self.__adjustable_values.append(guide)

    def add_guide(self, name: str, formula: str, isPreset: bool) -> None:
        guide = self.guide_factory.create_guide(formula, name, isPreset)
        self.__guides.append(guide)

    @property
    def adjustable_values(self) -> list[DmlGuide]:
        return self.__adjustable_values

    def calculate(self, width: float, height: float) -> None:
        self.__guide_name_to_value.clear()
        self.__store_guide_value("w", width)
        self.__store_guide_value("h", height)
        # Calculate guides in correct sequence
        self.__common_guides = self.guide_factory.create_common_guides()
        self.calculate_guides(self.__common_guides)
        self.calculate_guides(self.__adjustable_values)
        self.calculate_guides(self.__guides)

    def calculate_guides(self, guides: list[DmlGuide]) -> None:
        for guide in guides:
            # During calculation values of previously calculated guides will be used.
            # Old existing values of guides with same name are replaced by the new ones.
            self.__store_guide_value(guide.name, guide.formula.calculate(self))

    def clone(self) -> DmlGuides:
        lhs = DmlGuides()
        lhs.__guides = [guid.clone() for guid in self.__guides]
        lhs.__adjustable_values = [guid.clone() for guid in self.__adjustable_values]
        # Let's clone calculated values for more reliability.
        lhs.__guide_name_to_value = ObjToDoubleDictionary()
        enumerator = self.__guide_name_to_value.get_enumerator()
        while enumerator.move_next():
            lhs.__guide_name_to_value.add(enumerator.current_key, enumerator.current_value)
        if self.__common_guides is not None:
            lhs.__common_guides = [guid.clone() for guid in self.__common_guides]
        return lhs

    def create_custom_adjustable_values(self) -> None:
        count = len(self.adjustable_values)
        for i in range(count):
            self.add_adjustable_value(
                self.adjustable_values[i].name, self.adjustable_values[i].formula.source, False)

    @staticmethod
    def get_adjustable_values(adjustValues: list[DmlGuide]) -> list[int]:
        values: list[int] = []
        for guide in adjustValues:
            value = formatterpal.try_parse_int(guide.formula.source.split(" ")[1])
            values.append(value)
        return values

    def get_value(self, guideName: str) -> float:
        result = self.__guide_name_to_value[guideName]
        if ObjToDoubleDictionary.is_null_substitute(result):
            name_text = "" if guideName is None else guideName
            raise ArgumentOutOfRangeException(guideName, f"Guide with name '{name_text}' not found.")
        return result

    @property
    def guide_factory(self) -> IDmlGuideFactory:
        return self.__guide_factory

    @guide_factory.setter
    def guide_factory(self, value: IDmlGuideFactory) -> None:
        self.__guide_factory = value

    @property
    def guides(self) -> list[DmlGuide]:
        return self.__guides

    def has_custom_adjustable_values(self) -> bool:
        for guide in self.adjustable_values:
            if not guide.is_preset:
                return True
        return False

    def is_edited_preset_adjustable_values(self, presetName: str) -> bool:
        # Late import: the modules of DmlGeometry and DmlGeometryReader are written after this one.
        from aspose.words_foss.model.drawing.core.dml.readers.dmlgeometryreader import DmlGeometryReader

        preset_geom = DmlGeometryReader.get_preset_geometry(presetName)
        prst_adjust_values = DmlGuides.get_adjustable_values(preset_geom.guides.adjustable_values)
        curr_adjust_values = DmlGuides.get_adjustable_values(self.adjustable_values)

        # Chart have no adjustable values, we need to skip them.
        if (len(preset_geom.guides.adjustable_values) == 0
                or len(curr_adjust_values) == 0
                or arrayutil.is_array_equal(prst_adjust_values, curr_adjust_values)):
            return False

        return True

    def __store_guide_value(self, name: str, value: float) -> None:
        # Indexer-set semantics: an existing entry under this name is replaced.
        stored = ObjToDoubleDictionary()
        enumerator = self.__guide_name_to_value.get_enumerator()
        while enumerator.move_next():
            if enumerator.current_key != name:
                stored.add(enumerator.current_key, enumerator.current_value)
        stored.add(name, value)
        self.__guide_name_to_value = stored