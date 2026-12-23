from __future__ import annotations
from aspose.words_foss.rw.html.css.properties.cssindividualpropertydef import CssIndividualPropertyDef
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat import CssFontFaceFormat
    from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontsource import CssFontSource
    from aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue import CssFunctionValue
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csssrcpropertyvalue import CssSrcPropertyValue
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.values.cssvaluelist import CssValueList
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssFontFaceFormat = _lazy_import(globals(), 'CssFontFaceFormat', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfaceformat', 'CssFontFaceFormat')
    CssFontSource = _lazy_import(globals(), 'CssFontSource', 'aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontsource', 'CssFontSource')
    CssFunctionValue = _lazy_import(globals(), 'CssFunctionValue', 'aspose.words_foss.rw.html.css.rules.values.cssfunctionvalue', 'CssFunctionValue')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssSrcPropertyValue = _lazy_import(globals(), 'CssSrcPropertyValue', 'aspose.words_foss.rw.html.css.rules.propertyvalues.csssrcpropertyvalue', 'CssSrcPropertyValue')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')


class CssSrcPropertyDef(CssIndividualPropertyDef):
    def __init__(self) -> None:
        super().__init__("src", False, None)

    def create_individual_declaration(self, cssValues: CssValueList, startIndex: int, important: bool, isInQuirksMode: bool) -> tuple[CssDeclaration, int]:
        if startIndex == 0:
            property_value = self.create_property_value(cssValues, isInQuirksMode)
            if property_value is not None:
                affected_values = cssValues.count
                return (CssSpecifiedDeclaration(self.name, property_value, important), affected_values)

        affected_values = 0
        return (None, affected_values)

    def create_property_value(self, cssValues: CssValueList, isInQuirksMode: bool) -> CssPropertyValue:
        font_sources: list[CssFontSource] = []
        first = 0
        # Note that we step past the end of list in order to simplify the loop body. The last part is also processed
        # inside the loop.
        for last in range(cssValues.count + 1):
            is_delimeter = (last >= cssValues.count) or cssValues[last].equals(CssValue.comma())
            if is_delimeter:
                length = last - first
                if length > 0:
                    font_source = CssSrcPropertyDef.parse_font_source(cssValues.get_range(first, length))
                    if font_source is not None:
                        font_sources.append(font_source)
                first = last + 1

        return CssSrcPropertyValue(font_sources) if len(font_sources) > 0 else None

    @staticmethod
    def parse_font_source(cssValues: CssValueList) -> CssFontSource:
        if cssValues.count == 0:
            return None

        value = cssValues[0]

        if value.value_type == CssValueType.Function:
            if cssValues.count > 1:
                return None

            css_function = value

            if (css_function.name != "local") or (css_function.arguments.count < 1):
                return None

            font_name = CssSrcPropertyDef.parse_local_font_name(css_function.arguments)
            if isinstance(font_name, str) and stringutil.has_chars(font_name):
                return CssFontSource.create_local(font_name)
            return None

        if value.value_type == CssValueType.Uri:
            face_format = CssFontFaceFormat.Unknown
            font_uri = value.value

            if not (isinstance(font_uri, str) and stringutil.has_chars(font_uri)):
                return None

            if cssValues.count == 2:
                css_function = cssValues[1]
                if (
                    not isinstance(css_function, CssFunctionValue)
                    or (css_function.name != "format")
                    or (css_function.arguments.count != 1)
                ):
                    return None

                format_argument = css_function.arguments[0].value
                if not (isinstance(format_argument, str) and stringutil.has_chars(format_argument)):
                    return None
                face_format = CssSrcPropertyDef.parse_format_argument(format_argument)

            return CssFontSource.create_external(font_uri, face_format)

        return None

    @staticmethod
    def parse_format_argument(value: str) -> CssFontFaceFormat:
        name = value.strip().lower()
        if name == "truetype":
            return CssFontFaceFormat.TrueType
        if name == "woff":
            return CssFontFaceFormat.Woff
        if name == "embedded-opentype":
            return CssFontFaceFormat.EmbeddedOpentype
        if name == "woff2":
            return CssFontFaceFormat.Woff2
        if name == "collection":
            return CssFontFaceFormat.Collection
        if name == "svg":
            return CssFontFaceFormat.Svg
        if name == "opentype":
            return CssFontFaceFormat.OpenType
        return CssFontFaceFormat.Unknown

    @staticmethod
    def parse_local_font_name(cssValues: CssValueList) -> str:
        first_value_type = cssValues[0].value_type

        # A single string or identifier.
        if cssValues.count == 1 and (
            first_value_type == CssValueType.String or first_value_type == CssValueType.Identifier
        ):
            return cssValues[0].value

        # A series of identifiers separated by whitespace. For example, "src: local(Times New Roman)"
        if first_value_type == CssValueType.Identifier:
            font_name = StringBuilder()
            for i in range(cssValues.count):
                css_value = cssValues[i]
                if css_value.value_type != CssValueType.Identifier:
                    return None

                if font_name.length > 0:
                    font_name.append(" ")
                font_name.append(css_value.value)
            return font_name.to_string()

        # Nothing of the above. This is an error.
        return None