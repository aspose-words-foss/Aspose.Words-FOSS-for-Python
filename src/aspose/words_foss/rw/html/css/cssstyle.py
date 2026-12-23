from __future__ import annotations

from typing import Iterator, overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpropertyvalue import CssBackgroundPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.values.csscommavalue import CssCommaValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontpropertyvalue import CssFontPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.values.csshashvalue import CssHashValue
    from aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue import CssIdentifierValue
    from aspose.words_foss.rw.html.css.rules.values.csslengthvalue import CssLengthValue
    from aspose.words_foss.rw.html.css.rules.values.cssnumbervalue import CssNumberValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue import CssPageSizePropertyValue
    from aspose.words_foss.rw.html.css.rules.values.csspercentagevalue import CssPercentageValue
    from aspose.words_foss.rw.html.css.properties.csspropertydef import CssPropertyDef
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue import CssTextDecorationPropertyValue
    from aspose.words_foss.rw.html.css.cssunit import CssUnit
    from aspose.words_foss.rw.html.css.rules.values.cssurivalue import CssUriValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssBackgroundPropertyValue = _lazy_import(globals(), 'CssBackgroundPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssbackgroundpropertyvalue', 'CssBackgroundPropertyValue')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssCommaValue = _lazy_import(globals(), 'CssCommaValue', 'aspose.words_foss.rw.html.css.rules.values.csscommavalue', 'CssCommaValue')
    CssFontFamilyPropertyValue = _lazy_import(globals(), 'CssFontFamilyPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue', 'CssFontFamilyPropertyValue')
    CssFontPropertyValue = _lazy_import(globals(), 'CssFontPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontpropertyvalue', 'CssFontPropertyValue')
    CssFunctionValue = _lazy_import(globals(), 'CssFunctionValue', 'aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue', 'CssFunctionValue')
    CssHashValue = _lazy_import(globals(), 'CssHashValue', 'aspose.words_foss.rw.html.css.rules.values.csshashvalue', 'CssHashValue')
    CssIdentifierValue = _lazy_import(globals(), 'CssIdentifierValue', 'aspose.words_foss.rw.html.css.rules.values.cssidentifiervalue', 'CssIdentifierValue')
    CssLengthValue = _lazy_import(globals(), 'CssLengthValue', 'aspose.words_foss.rw.html.css.rules.values.csslengthvalue', 'CssLengthValue')
    CssNumberValue = _lazy_import(globals(), 'CssNumberValue', 'aspose.words_foss.rw.html.css.rules.values.cssnumbervalue', 'CssNumberValue')
    CssPageSizePropertyValue = _lazy_import(globals(), 'CssPageSizePropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspagesizepropertyvalue', 'CssPageSizePropertyValue')
    CssPercentageValue = _lazy_import(globals(), 'CssPercentageValue', 'aspose.words_foss.rw.html.css.rules.values.csspercentagevalue', 'CssPercentageValue')
    CssPropertyValue = _lazy_import(globals(), 'CssPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue', 'CssPropertyValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssStringValue = _lazy_import(globals(), 'CssStringValue', 'aspose.words_foss.rw.html.css.rules.values.cssstringvalue', 'CssStringValue')
    CssTextDecorationPropertyValue = _lazy_import(globals(), 'CssTextDecorationPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csstextdecorationpropertyvalue', 'CssTextDecorationPropertyValue')
    CssUnit = _lazy_import(globals(), 'CssUnit', 'aspose.words_foss.rw.html.css.cssunit', 'CssUnit')
    CssUriValue = _lazy_import(globals(), 'CssUriValue', 'aspose.words_foss.rw.html.css.rules.values.cssurivalue', 'CssUriValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueList = _lazy_import(globals(), 'CssValueList', 'aspose.words_foss.rw.html.css.rules.values.cssvaluelist', 'CssValueList')


class CssStyle:

    def __init__(self) -> None:
        self.__declaration_builder: CssDeclarationCollectionBuilder = CssDeclarationCollectionBuilder()

    def add_or_replace(self, declaration: CssDeclaration) -> None:
        self.__declaration_builder.add_or_replace(declaration)

    def add_properties_from(self, cssStyle: CssStyle) -> None:
        if cssStyle is not None:
            self.__declaration_builder.add_or_replace(
                list(cssStyle.__declaration_builder.get_enumerator()))

    @property
    def count(self) -> int:
        return self.__declaration_builder.count

    def get_declarations(self) -> CssDeclarationCollection:
        return self.__declaration_builder.get_declarations()

    def get_enumerator(self) -> Iterator[CssDeclaration]:
        return self.__declaration_builder.get_enumerator()

    def __iter__(self):
        return iter(self.get_enumerator())

    def remove(self, key: str) -> None:
        self.__declaration_builder.remove(key)

    def set_background(self, color: DrColor) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(
                "background",
                CssBackgroundPropertyValue(CssHashValue.from_color(color), None, None, None, None)))

    @overload
    def set_border(self, style: CssValue, width: CssValue, color: CssValue, /) -> None: ...
    @overload
    def set_border(self, borderPropertyDef: CssPropertyDef, style: CssValue, width: CssValue, color: CssValue, /) -> None: ...
    def set_border(self, style: CssValue | CssPropertyDef, width: CssValue, color: CssValue, color_4: CssValue = ..., /) -> None:
        if color_4 is ...:
            from aspose.words_foss.rw.html.css.properties import csspropertydeffactory
            border_property_def = csspropertydeffactory.get_property_def("border")
            border_style, border_width, border_color = style, width, color
        else:
            border_property_def = style
            border_style, border_width, border_color = width, color, color_4
        values = CssValueList(border_style)
        if border_width is not None:
            values.add(border_width)
        if border_color is not None:
            values.add(border_color)
        declarations = border_property_def.create_declarations(values, False, False)
        self.__declaration_builder.add_or_replace(declarations)

    def set_border_bottom(self, style: CssValue, width: CssValue, color: CssValue) -> None:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory
        border_property_def = csspropertydeffactory.get_property_def("border-bottom")
        self.set_border(border_property_def, style, width, color)

    def set_border_right(self, style: CssValue, width: CssValue, color: CssValue) -> None:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory
        border_property_def = csspropertydeffactory.get_property_def("border-right")
        self.set_border(border_property_def, style, width, color)

    def set_color(self, name: str, value: DrColor) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssHashValue.from_color(value)))

    def set_font(self, fontSize: CssValue, fontFamily: CssValue) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration("font", CssFontPropertyValue(fontSize, fontFamily)))

    def set_font_family(self, *fontFamilyNames: str) -> None:
        if len(fontFamilyNames) != 0:
            values = CssValueList()
            for font_family_name in fontFamilyNames:
                values.add(CssValue.create_font_family_value(font_family_name))
            self.__declaration_builder.add_or_replace(
                CssSpecifiedDeclaration("font-family", CssFontFamilyPropertyValue(values)))

    def set_function(self, name: str, functionName: str, functionArgs: CssValueList) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssFunctionValue(functionName, functionArgs)))

    def set_identifier(self, name: str, value: str) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssIdentifierValue(value)))

    def set_length(self, name: str, value: float, unit: CssUnit) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssLengthValue(value, unit)))

    def set_linear_gradient_background(self, linearGradientValues: CssValueList) -> None:
        collection = CssValueList()
        for linear_gradient_value in linearGradientValues:
            if collection.count > 0:
                collection.add(CssCommaValue())
            collection.add(linear_gradient_value)
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration("background", CssBackgroundPropertyValue(collection)))

    def set_list(self, name: str, values: CssValueList) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssPropertyValue(values)))

    @overload
    def set_margin(self, top: CssValue, right: CssValue, bottom: CssValue, left: CssValue, /) -> None: ...
    @overload
    def set_margin(self, top: float, right: float, bottom: float, left: float, /) -> None: ...
    def set_margin(self, top: CssValue | float, right: CssValue | float, bottom: CssValue | float, left: CssValue | float, /) -> None:
        if isinstance(top, (int, float)):
            self.set_margin(
                CssLengthValue(float(top), CssUnit.Pt),
                CssLengthValue(float(right), CssUnit.Pt),
                CssLengthValue(float(bottom), CssUnit.Pt),
                CssLengthValue(float(left), CssUnit.Pt))
            return
        self.__declaration_builder.add_or_replace(CssSpecifiedDeclaration("margin-top", top))
        self.__declaration_builder.add_or_replace(CssSpecifiedDeclaration("margin-right", right))
        self.__declaration_builder.add_or_replace(CssSpecifiedDeclaration("margin-bottom", bottom))
        self.__declaration_builder.add_or_replace(CssSpecifiedDeclaration("margin-left", left))

    def set_number(self, name: str, value: float) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssNumberValue(value)))

    def set_padding(self, top: float, right: float, bottom: float, left: float) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration("padding-top", CssLengthValue(top, CssUnit.Pt)))
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration("padding-right", CssLengthValue(right, CssUnit.Pt)))
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration("padding-bottom", CssLengthValue(bottom, CssUnit.Pt)))
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration("padding-left", CssLengthValue(left, CssUnit.Pt)))

    def set_page_size(self, width: float, height: float, unit: CssUnit) -> None:
        width_value = CssLengthValue(width, unit)
        if mathutil.are_equal(width, height):
            value = CssPageSizePropertyValue.create_length(width_value)
        else:
            value = CssPageSizePropertyValue.create_length(width_value, CssLengthValue(height, unit))
        self.__declaration_builder.add_or_replace(CssSpecifiedDeclaration("size", value))

    def set_percentage(self, name: str, value: float) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssPercentageValue(value)))

    @overload
    def set_string(self, name: str, value: str, /) -> None: ...
    @overload
    def set_string(self, name: str, value: str, writeEmptyValue: bool, /) -> None: ...
    def set_string(self, name: str, value: str, writeEmptyValue: bool = ..., /) -> None:
        if writeEmptyValue is ...:
            writeEmptyValue = False
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssStringValue(value)))

    @overload
    def set_text_decoration(self, cssValues: CssValueList, /) -> None: ...
    @overload
    def set_text_decoration(self, value: str, /) -> None: ...
    def set_text_decoration(self, cssValues: CssValueList | str, /) -> None:
        if isinstance(cssValues, str):
            if stringutil.has_chars(cssValues):
                self.__declaration_builder.add_or_replace(
                    CssSpecifiedDeclaration(
                        "text-decoration",
                        CssTextDecorationPropertyValue(CssIdentifierValue(cssValues))))
        else:
            self.__declaration_builder.add_or_replace(
                CssSpecifiedDeclaration(
                    "text-decoration",
                    CssTextDecorationPropertyValue(cssValues)))

    def set_uri(self, name: str, uriValue: str) -> None:
        self.__declaration_builder.add_or_replace(
            CssSpecifiedDeclaration(name, CssUriValue(uriValue)))

    def to_css(self) -> str:
        if self.__declaration_builder.count != 0:
            return self.__declaration_builder.get_declarations().to_css()
        return ""

    def to_string(self) -> str:
        return self.to_css()

    def __str__(self) -> str:
        return self.to_string()

    def __getitem__(self, name: str) -> CssPropertyValue:
        declaration = self.__declaration_builder[name]
        return None if declaration is None else declaration.value

    def __setitem__(self, name: str, value: CssPropertyValue) -> None:
        self.__declaration_builder.add_or_replace(CssSpecifiedDeclaration(name, value))