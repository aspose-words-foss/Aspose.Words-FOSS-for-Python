from __future__ import annotations

import sys
from typing import TYPE_CHECKING, Iterator, overload

from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.drawing.drcolor import DrColor
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationflags import CssDeclarationFlags
    from aspose.words_foss.rw.html.css.rules.cssdeclarationhashtable import CssDeclarationHashtable
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.rw.html.css.rules.csspropertynamecomparer import CssPropertyNameComparer
    from aspose.words_foss.rw.html.css.rules.values.cssvaluetype import CssValueType
    from aspose.words_foss.model.fonts.documentfontprovider import DocumentFontProvider
    from dotnet.collections import SortedList
    from dotnet.encoding import StringBuilder
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssDeclaration = _lazy_import(globals(), 'CssDeclaration', 'aspose.words_foss.rw.html.css.rules.cssdeclaration', 'CssDeclaration')
    CssDeclarationFlags = _lazy_import(globals(), 'CssDeclarationFlags', 'aspose.words_foss.rw.html.css.rules.cssdeclarationflags', 'CssDeclarationFlags')
    CssDeclarationHashtable = _lazy_import(globals(), 'CssDeclarationHashtable', 'aspose.words_foss.rw.html.css.rules.cssdeclarationhashtable', 'CssDeclarationHashtable')
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')
    CssPropertyNameComparer = _lazy_import(globals(), 'CssPropertyNameComparer', 'aspose.words_foss.rw.html.css.rules.csspropertynamecomparer', 'CssPropertyNameComparer')
    CssValueType = _lazy_import(globals(), 'CssValueType', 'aspose.words_foss.rw.html.css.rules.values.cssvaluetype', 'CssValueType')
    SortedList = _lazy_import(globals(), 'SortedList', 'dotnet.collections', 'SortedList')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.cssfontfaceprovider import CssFontFaceProvider


def _to_int32(value: int) -> int:
    return ((value + 0x80000000) & 0xFFFFFFFF) - 0x80000000


class CssDeclarationCollection:
    Empty: CssDeclarationCollection

    @overload
    def __init__(self) -> None: ...
    @overload
    def __init__(self, declaration: CssDeclaration, /) -> None: ...
    @overload
    def __init__(self, *declarations: CssDeclaration) -> None: ...
    @overload
    def __init__(self, declarations: CssDeclarationHashtable, /) -> None: ...
    def __init__(self, *declarations: CssDeclaration | list[CssDeclaration] | CssDeclarationHashtable) -> None:
        self.__declarations: CssDeclarationHashtable
        if len(declarations) == 1 and isinstance(declarations[0], CssDeclarationHashtable):
            hashtable = declarations[0]
            self.__declarations = hashtable
            return
        self.__declarations = CssDeclarationHashtable()
        if len(declarations) == 1 and isinstance(declarations[0], CssDeclaration):
            self.__declarations.add(declarations[0])
        elif len(declarations) == 1:
            self.__declarations.add(list(declarations[0]))
        elif len(declarations) > 1:
            self.__declarations.add(list(declarations))
        self.__declarations.make_read_only()

    def contains_identifier(self, propertyName: str, value: str) -> bool:
        return stringutil.equals_ignore_case(self.get_identifier(propertyName), value)

    @property
    def count(self) -> int:
        return self.__declarations.count

    def debug_check_all_computed(self) -> None:
        from aspose.words_foss.rw.html.css.rules.csscomputeddeclaration import CssComputedDeclaration

        for declaration in self.__declarations.get_enumerator():
            if not isinstance(declaration, CssComputedDeclaration):
                pass

    @overload
    def equals(self, obj: object, /) -> bool: ...
    @overload
    def equals(self, other: CssDeclarationCollection, /) -> bool: ...
    def equals(self, obj: object | CssDeclarationCollection, /) -> bool:
        if obj is None:
            return False
        if obj is self:
            return True
        if type(obj) is not type(self):
            return False
        other = obj
        if self.__declarations.count != other.__declarations.count:
            return False
        for this_declaration in self.__declarations.get_enumerator():
            other_declaration = other.__declarations[this_declaration.property_]
            if not this_declaration.equals(other_declaration):
                return False
            this_flags = self.get_flags(this_declaration.property_)
            other_flags = other.get_flags(this_declaration.property_)
            if this_flags != other_flags:
                return False
        return True

    def get_color(self, propertyName: str) -> DrColor:
        declaration = self[propertyName]
        return declaration.value.parse_as_color() if declaration is not None else None

    def get_css_length(self, propertyName: str) -> CssLength:
        from aspose.words_foss.rw.html.css import cssutil

        declaration = self[propertyName]
        value = cssutil.length_to_point(declaration.value) if declaration is not None else 0.0
        is_default = (declaration is None) or self.is_user_agent(propertyName)
        return CssLength(value, not is_default)

    def get_enumerator(self) -> Iterator[CssDeclaration]:
        return self.__declarations.get_enumerator()

    def get_flags(self, property: str) -> CssDeclarationFlags:
        return self.__declarations.get_flags(property)

    @overload
    def get_font_name(self, propertyName: str, cssFontFaceProvider: CssFontFaceProvider, fontProvider: DocumentFontProvider, /) -> str: ...
    @overload
    def get_font_name(self, cssFontFaceProvider: CssFontFaceProvider, fontProvider: DocumentFontProvider, /) -> str: ...
    def get_font_name(self, propertyName: str | CssFontFaceProvider, cssFontFaceProvider: CssFontFaceProvider | DocumentFontProvider, fontProvider: DocumentFontProvider = ..., /) -> str:
        if fontProvider is ...:
            return self.get_font_name("font-family", propertyName, cssFontFaceProvider)

        from aspose.words_foss.rw.html.css.rules.propertyvalues.cssfontfamilypropertyvalue import CssFontFamilyPropertyValue

        font_family_declaration = self[propertyName]
        if font_family_declaration is None:
            return ""
        if not isinstance(font_family_declaration.value, CssFontFamilyPropertyValue):
            return ""

        # Check fonts from the "font-family" list for availability and return the name of the first font that is available.
        # Return the last font name from the list in case none of the fonts is available.
        resolved_font_name = ""
        for i in range(font_family_declaration.value.count):
            font_family_value = font_family_declaration.value[i]
            value_type = font_family_value.value_type
            if value_type == CssValueType.Identifier:
                requested_font_family = self.get_generic_font_family(font_family_value.value)
            elif value_type == CssValueType.String:
                requested_font_family = font_family_value.value
            else:
                continue

            # Here, we are trying to import the requested font from the @font-face CSS rule.
            if cssFontFaceProvider is not None:
                cssFontFaceProvider.import_font_face_to_document(requested_font_family)

            # The font provider and font settings resolve the font name, so that a customer can control font substitution.
            resolved_font = fontProvider.get_font_name_for_html(requested_font_family)
            if resolved_font is not None:
                resolved_font_name = resolved_font
                break

            resolved_font_name = requested_font_family
        return resolved_font_name

    @staticmethod
    def get_generic_font_family(value: str) -> str:
        lowered = value.lower()
        if lowered == "serif":
            result = "Times New Roman"
        elif lowered == "sans-serif":
            result = "Arial"
        elif lowered == "cursive":
            # http://www.kayskreations.net/fonts/fonttb.html
            # http://www.ampsoft.net/webdesign-l/WindowsMacFonts.html
            result = "Comic Sans MS"
        elif lowered == "fantasy":
            # At the moment lets default to Arial. No browser-safe defaults.
            result = "Arial"
        elif lowered == "monospace":
            result = "Courier New"
        else:
            # If we cannot recognize the value as a generic family name, we just use it as a font name.
            result = value
        return result

    def get_hash_code(self) -> int:
        hash_code = 0
        for declaration in self.__declarations.get_enumerator():
            hash_code = _to_int32(hash_code * 397) ^ declaration.get_hash_code()
            hash_code = _to_int32(hash_code * 397) ^ int(self.get_flags(declaration.property_))
        return hash_code

    def get_hashtable(self) -> CssDeclarationHashtable:
        return self.__declarations

    def get_identifier(self, propertyName: str) -> str:
        declaration = self[propertyName]
        is_identifier = declaration is not None and declaration.has_single_value_of_type(CssValueType.Identifier)
        return declaration.value.first_value.value if is_identifier else ""

    def get_identifier_or_string(self, propertyName: str) -> str:
        declaration = self[propertyName]
        if declaration is not None and declaration.value.count == 1:
            css_value = declaration.value.first_value
            if css_value.value_type == CssValueType.Identifier or css_value.value_type == CssValueType.String:
                return css_value.value
        return ""

    def get_length(self, propertyName: str) -> float:
        from aspose.words_foss.rw.html.css import cssutil

        declaration = self[propertyName]
        return cssutil.length_to_point(declaration.value) if declaration is not None else -sys.float_info.max

    def get_number(self, propertyName: str) -> float:
        declaration = self[propertyName]
        is_number = declaration is not None and declaration.has_single_value_of_type(CssValueType.Number)
        return declaration.value.first_value.double_value if is_number else -sys.float_info.max

    def get_percentage(self, propertyName: str) -> float:
        declaration = self[propertyName]
        is_percentage = declaration is not None and declaration.has_single_value_of_type(CssValueType.Percentage)
        return declaration.value.first_value.double_value if is_percentage else -sys.float_info.max

    def get_shorthand_version(self) -> CssDeclarationCollection:
        from aspose.words_foss.rw.html.css.properties import csspropertydeffactory

        shorthand_properties = csspropertydeffactory.shorthand_properties()

        # Normally only a small subset of declarations is reducible to shorthands, so check reducibility first.
        is_reducible = False
        for shorthand_prop in shorthand_properties:
            if shorthand_prop.can_reduce(self):
                is_reducible = True
                break
        if not is_reducible:
            return self

        from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder

        modified_collection = CssDeclarationCollectionBuilder(self)
        for shorthand_prop in shorthand_properties:
            shorthand_prop.reduce(modified_collection)
        return modified_collection.get_declarations()

    def get_string(self, propertyName: str) -> str:
        declaration = self[propertyName]
        is_string = declaration is not None and declaration.has_single_value_of_type(CssValueType.String)
        return declaration.value.first_value.value if is_string else ""

    def get_uri(self, propertyName: str) -> str:
        declaration = self[propertyName]
        is_uri = declaration is not None and declaration.has_single_value_of_type(CssValueType.Uri)
        return declaration.value.first_value.value if is_uri else ""

    def is_user_agent(self, property: str) -> bool:
        return self.__declarations.get_flag(property, CssDeclarationFlags.UserAgent)

    def to_css(self) -> str:
        sorted_list = SortedList(CssPropertyNameComparer())
        for declaration in self.__declarations.get_enumerator():
            sorted_list.add(declaration.property_, declaration)

        sb = StringBuilder()
        for pair in sorted_list:
            if sb.length > 0:
                sb.append("; ")
            pair.value.to_css(sb)
        return sb.to_string()

    def to_string(self) -> str:
        return self.to_css()

    def without_user_agent_declarations(self, userAgentPropertiesToRemove: list[str]) -> CssDeclarationCollection:
        if userAgentPropertiesToRemove is None or len(userAgentPropertiesToRemove) == 0:
            return self

        from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder

        # The result builder is initialized lazily, because in the most common scenario there's nothing to remove.
        modified_collection = None
        for property_ in userAgentPropertiesToRemove:
            # Remove the property if its value is user-agent default.
            if (self.get_flags(property_) & CssDeclarationFlags.UserAgent) != 0:
                if modified_collection is None:
                    modified_collection = CssDeclarationCollectionBuilder(self)
                modified_collection.remove(property_)
        return modified_collection.get_declarations() if modified_collection is not None else self

    def __getitem__(self, property: str) -> CssDeclaration:
        return self.__declarations[property]

    def __str__(self) -> str:
        return self.to_string()

    def __eq__(self, other: object) -> bool:
        return self.equals(other)

    def __hash__(self) -> int:
        return self.get_hash_code()

    def __iter__(self):
        return iter(self.get_enumerator())

    @classmethod
    def _static_init(cls) -> None:
        cls.Empty = CssDeclarationCollection()


CssDeclarationCollection._static_init()