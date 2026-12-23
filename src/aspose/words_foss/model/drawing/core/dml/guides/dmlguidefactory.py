from __future__ import annotations
from typing import overload

from aspose.words_foss.model.drawing.core.dml.guides.idmlguidefactory import IDmlGuideFactory
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentNullException
    from aspose.words_foss.model.drawing.core.dml.guides.dmlguide import DmlGuide
    from aspose.words_foss.model.drawing.core.dml.guides.dmlformulafactory import DmlFormulaFactory
    from aspose.words_foss.model.drawing.core.dml.guides.idmlformulafactory import IDmlFormulaFactory
else:
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    DmlGuide = _lazy_import(globals(), 'DmlGuide', 'aspose.words_foss.model.drawing.core.dml.guides.dmlguide', 'DmlGuide')
    DmlFormulaFactory = _lazy_import(globals(), 'DmlFormulaFactory', 'aspose.words_foss.model.drawing.core.dml.guides.dmlformulafactory', 'DmlFormulaFactory')


class DmlGuideFactory(IDmlGuideFactory):
    def __init__(self) -> None:
        self.__formula_factory: IDmlFormulaFactory = DmlFormulaFactory()

    def create_common_guides(self) -> list[DmlGuide]:
        common_guides: list[DmlGuide] = []
        common_guides.append(self.create_guide("val 16200000", "3cd4"))
        common_guides.append(self.create_guide("val 8100000", "3cd8"))
        common_guides.append(self.create_guide("val 13500000", "5cd8"))
        common_guides.append(self.create_guide("val 18900000", "7cd8"))
        common_guides.append(self.create_guide("val 10800000", "cd2"))
        common_guides.append(self.create_guide("val 5400000", "cd4"))
        common_guides.append(self.create_guide("val 2700000", "cd8"))

        common_guides.append(self.create_guide("val h", "b"))
        common_guides.append(self.create_guide("val 0", "l"))
        common_guides.append(self.create_guide("val 0", "t"))
        common_guides.append(self.create_guide("val w", "r"))

        common_guides.append(self.create_guide("*/ w 1.0 2.0", "hc"))
        common_guides.append(self.create_guide("*/ h 1.0 2.0", "hd2"))
        common_guides.append(self.create_guide("*/ h 1.0 3.0", "hd3"))  # Not described in specs
        common_guides.append(self.create_guide("*/ h 1.0 4.0", "hd4"))
        common_guides.append(self.create_guide("*/ h 1.0 5.0", "hd5"))
        common_guides.append(self.create_guide("*/ h 1.0 6.0", "hd6"))
        common_guides.append(self.create_guide("*/ h 1.0 8.0", "hd8"))

        common_guides.append(self.create_guide("*/ h 1.0 2.0", "vc"))
        common_guides.append(self.create_guide("*/ w 1.0 2.0", "wd2"))
        common_guides.append(self.create_guide("*/ w 1.0 3.0", "wd3"))  # Not described in specs
        common_guides.append(self.create_guide("*/ w 1.0 4.0", "wd4"))
        common_guides.append(self.create_guide("*/ w 1.0 5.0", "wd5"))
        common_guides.append(self.create_guide("*/ w 1.0 6.0", "wd6"))
        common_guides.append(self.create_guide("*/ w 1.0 8.0", "wd8"))
        common_guides.append(self.create_guide("*/ w 1.0 10.0", "wd10"))

        # WORDSNET-26190
        # Text box rectangle for rtTriangle preset had an unrecognized value.
        common_guides.append(self.create_guide("*/ w 1.0 12.0", "wd12"))  # Not described in specs

        common_guides.append(self.create_guide("*/ w 1.0 32.0", "wd32"))  # Not described in specs

        common_guides.append(self.create_guide("max w h", "ls"))
        common_guides.append(self.create_guide("min w h", "ss"))
        common_guides.append(self.create_guide("*/ ss 1.0 2.0", "ssd2"))
        common_guides.append(self.create_guide("*/ ss 1.0 4.0", "ssd4"))
        common_guides.append(self.create_guide("*/ ss 1.0 6.0", "ssd6"))
        common_guides.append(self.create_guide("*/ ss 1.0 8.0", "ssd8"))
        common_guides.append(self.create_guide("*/ ss 1.0 16.0", "ssd16"))
        common_guides.append(self.create_guide("*/ ss 1.0 32.0", "ssd32"))  # Not described in specs
        return common_guides

    @overload
    def create_guide(self, formula: str, name: str, isPreset: bool, /) -> DmlGuide: ...
    @overload
    def create_guide(self, formula: str, name: str, /) -> DmlGuide: ...
    def create_guide(self, formula: str, name: str, isPreset: bool = ..., /) -> DmlGuide:
        if formula is None:
            raise ArgumentNullException("formula")
        if name is None:
            raise ArgumentNullException("name")
        if isPreset is ...:
            isPreset = False
        dml_formula = self.formula_factory.create(formula)
        return DmlGuide(name, dml_formula, isPreset)

    @property
    def formula_factory(self) -> IDmlFormulaFactory:
        return self.__formula_factory

    @formula_factory.setter
    def formula_factory(self, value: IDmlFormulaFactory) -> None:
        self.__formula_factory = value