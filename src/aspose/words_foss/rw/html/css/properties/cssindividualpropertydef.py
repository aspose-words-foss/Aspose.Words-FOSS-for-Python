from __future__ import annotations
import sys
from typing import overload

from aspose.words_foss.rw.html.css.properties.csspropertydef import CssPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.cssutil import relative_length_to_point
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    relative_length_to_point = _lazy_import(globals(), 'relative_length_to_point', 'aspose.words_foss.rw.html.css.cssutil', 'relative_length_to_point')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')


class CssIndividualPropertyDef(CssPropertyDef):
    def __init__(self, name: str, inherited: bool, initialValue: CssPropertyValue) -> None:
        super().__init__(name, inherited)
        self.__initial_value: CssPropertyValue = initialValue

    @staticmethod
    def compute_relative_length_value(specifiedValue: CssPropertyValue, cssContext: CssCascadeContext) -> CssPropertyValue:
        if specifiedValue.count == 1 and specifiedValue.first_value.value_type == CssValueType.Length:
            css_length = specifiedValue.first_value
            if css_length.is_relative:
                absolute_length = relative_length_to_point(
                    css_length,
                    cssContext.root_element_declarations,
                    cssContext.element_font_size)
                if not mathutil.are_equal(absolute_length, -sys.float_info.max):
                    return CssPropertyValue(CssLengthValue(absolute_length, CssUnit.Pt))

        return specifiedValue

    def create_declaration(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool) -> CssDeclaration:
        # The 'inherit' and 'initial' values are allowed for all CSS properties.
        if cssValues.count == 1 and cssValues[0].equals(CssValue.inherit()):
            property_value = CssPropertyValue(CssValue.inherit())
        elif cssValues.count == 1 and cssValues[0].equals(CssValue.initial()):
            property_value = CssPropertyValue(CssValue.initial())
        else:
            property_value = self.create_property_value(cssValues, isInQuirksMode)

        return CssSpecifiedDeclaration(self.name, property_value, important) if property_value is not None else None

    @overload
    def create_declarations(self, cssValues: CssValueList, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...
    @overload
    def create_declarations(self, cssValue: CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection: ...
    def create_declarations(self, cssValues: CssValueList | CssValue, important: bool, isInQuirksMode: bool, /) -> CssDeclarationCollection:
        if isinstance(cssValues, CssValue):
            return CssPropertyDef.create_declarations(self, cssValues, important, isInQuirksMode)

        declaration = self.create_declaration(cssValues, important, isInQuirksMode)
        return CssDeclarationCollection(declaration) if declaration is not None else None

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        raise NotImplementedError

    def create_inherit_declaration(self, important: bool) -> CssDeclaration:
        return CssSpecifiedDeclaration(self.name, CssPropertyValue(CssValue.inherit()), important)

    def create_initial_declaration(self, important: bool) -> CssDeclaration:
        return CssSpecifiedDeclaration(self.name, self.__initial_value, important) if self.__initial_value is not None else None

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        raise NotImplementedError

    @property
    def initial_value(self) -> CssPropertyValue:
        return self.__initial_value

    @property
    def property_name(self) -> str:
        return self.name

    def to_computed_value(self, specifiedValue: CssPropertyValue, cssContext: CssCascadeContext) -> CssPropertyValue:
        if specifiedValue.count > 0 and specifiedValue.is_initial and self.__initial_value is not None:
            specifiedValue = self.__initial_value

        return self.to_computed_value_core(specifiedValue, cssContext)

    def to_computed_value_core(self, specifiedValue: CssPropertyValue, cssContext: CssCascadeContext) -> CssPropertyValue:
        return CssIndividualPropertyDef.compute_relative_length_value(specifiedValue, cssContext)