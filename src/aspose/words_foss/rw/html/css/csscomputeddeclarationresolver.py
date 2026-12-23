from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.properties import csspropertydeffactory
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.base import mathutil
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration import CssSpecifiedDeclaration
    from aspose.words_foss.rw.html.css.rules.csscomputeddeclaration import CssComputedDeclaration
    from aspose.words_foss.rw.html.css.properties.csscascadecontext import CssCascadeContext
    from aspose.words_foss.rw.html.css.rules.propertyvalues.csspropertyvalue import CssPropertyValue
else:
    csspropertydeffactory = _lazy_import(globals(), 'csspropertydeffactory', 'aspose.words_foss.rw.html.css.properties', 'csspropertydeffactory')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssSpecifiedDeclaration = _lazy_import(globals(), 'CssSpecifiedDeclaration', 'aspose.words_foss.rw.html.css.rules.cssspecifieddeclaration', 'CssSpecifiedDeclaration')
    CssComputedDeclaration = _lazy_import(globals(), 'CssComputedDeclaration', 'aspose.words_foss.rw.html.css.rules.csscomputeddeclaration', 'CssComputedDeclaration')
    CssCascadeContext = _lazy_import(globals(), 'CssCascadeContext', 'aspose.words_foss.rw.html.css.properties.csscascadecontext', 'CssCascadeContext')


class CssComputedDeclarationResolver:
    def __init__(self, applyFormattingAsMsWord: bool) -> None:
        self.__apply_formatting_as_ms_word: bool = applyFormattingAsMsWord

    @staticmethod
    def compute_declaration(declaration: CssSpecifiedDeclaration, cssContext: CssCascadeContext) -> CssComputedDeclaration:
        property_def = csspropertydeffactory.get_property_def(declaration.property_)
        computed_value = property_def.to_computed_value(declaration.value, cssContext)
        return CssComputedDeclaration(property_def, computed_value, declaration.important, declaration.value)

    def compute_declarations(self, declarations: CssDeclarationCollection, parentDeclarations: CssDeclarationCollection, rootDeclarations: CssDeclarationCollection, isPseudoElement: bool) -> CssDeclarationCollection:
        # Skip empty collections since Java throws on them.
        if declarations.count == 0:
            return CssDeclarationCollection.Empty

        # SPEED. It is actually faster to check whether any declarations should be computed and return fast in case no
        # changes are needed.
        declarations_to_compute: list[CssSpecifiedDeclaration] = []
        declarations_to_remove: list[CssDeclaration] = []
        for declaration in declarations:
            specified_declaration = declaration if isinstance(declaration, CssSpecifiedDeclaration) else None
            if specified_declaration is None:
                # Declaration has been computed already.
                continue

            if specified_declaration.value.is_inherit:
                # If a declaration has the 'inherit' value here, it computes to a default value and thus must be skipped,
                # because all non-default 'inherit' values have already been replaced in the inheritance resolver.
                declarations_to_remove.append(declaration)
                continue

            declarations_to_compute.append(specified_declaration)

        if (len(declarations_to_compute) == 0) and (len(declarations_to_remove) == 0):
            return declarations

        # Compute this element's font size first, because relative values of some properties (for instance, 'line-heigth')
        # refer to the element's font size.
        font_size = cssutil.DefaultFontSize

        # According to the CSS specification, the font size should be taken from the HTML element. MS Word, however,
        # always uses a fixed font size value during import altChunk.
        if not self.__apply_formatting_as_ms_word:
            font_size_declaration = declarations["font-size"]
            if font_size_declaration is not None:
                specified_element_font_size = font_size_declaration if isinstance(font_size_declaration, CssSpecifiedDeclaration) else None

                if specified_element_font_size is not None:
                    css_context_without_font_size = CssCascadeContext(
                        rootDeclarations,
                        parentDeclarations,
                        0.0,
                        isPseudoElement)
                    computed_element_font_size = self.compute_declaration(specified_element_font_size, css_context_without_font_size)
                else:
                    computed_element_font_size = font_size_declaration

                font_size = cssutil.length_to_point(computed_element_font_size.value.first_value)
                if mathutil.is_min_value(font_size):
                    font_size = cssutil.DefaultFontSize

        css_context = CssCascadeContext(rootDeclarations, parentDeclarations, font_size, isPseudoElement)

        computed_declaration_builder = CssDeclarationCollectionBuilder(declarations)
        for declaration in declarations_to_remove:
            computed_declaration_builder.remove(declaration.property_)
        for specified_declaration in declarations_to_compute:
            computed_declaration_builder.replace(self.compute_declaration(specified_declaration, css_context))

        return computed_declaration_builder.get_declarations()

    @staticmethod
    def copy_color_to_border_color(declarations: CssDeclarationCollectionBuilder, colorValue: CssPropertyValue, borderColorPropertyName: str) -> None:
        if declarations[borderColorPropertyName] is not None:
            return

        border_color_property_def = csspropertydeffactory.get_property_def(borderColorPropertyName)
        declarations.add(CssComputedDeclaration(border_color_property_def, colorValue, False, colorValue))
        # The declaration we have created is considered a part of the user-agent CSS.
        declarations.mark_user_agent(borderColorPropertyName)

    def resolve_interdependency(self, declarations: CssDeclarationCollection) -> CssDeclarationCollection:
        # WORDSNET-23496 In common case MS Word doesn't use the 'color' CSS property to
        # specify a border property. We mimic MS Word behavior during import altChunk.
        if self.__apply_formatting_as_ms_word:
            return declarations

        # WORDSNET-14473 If an element's border color is not specified with a border property,
        # user agents must use the value of the element's 'color' property as the computed value for the border color.
        color = declarations["color"]
        has_all_borders_color = (
            (declarations["border-top-color"] is not None)
            and (declarations["border-right-color"] is not None)
            and (declarations["border-bottom-color"] is not None)
            and (declarations["border-left-color"] is not None)
        )

        # The fast path: no changes needed.
        if (color is None) or has_all_borders_color:
            return declarations

        resolved_declarations_builder = CssDeclarationCollectionBuilder(declarations)
        self.copy_color_to_border_color(resolved_declarations_builder, color.value, "border-top-color")
        self.copy_color_to_border_color(resolved_declarations_builder, color.value, "border-right-color")
        self.copy_color_to_border_color(resolved_declarations_builder, color.value, "border-bottom-color")
        self.copy_color_to_border_color(resolved_declarations_builder, color.value, "border-left-color")
        return resolved_declarations_builder.get_declarations()

    @overload
    def resolve_to_computed(self, declarations: CssDeclarationCollection, /) -> CssDeclarationCollection: ...
    @overload
    def resolve_to_computed(self, declarations: CssDeclarationCollection, parentDeclarations: CssDeclarationCollection, rootDeclarations: CssDeclarationCollection, isPseudoElement: bool, /) -> CssDeclarationCollection: ...
    def resolve_to_computed(self, declarations: CssDeclarationCollection, parentDeclarations: CssDeclarationCollection = ..., rootDeclarations: CssDeclarationCollection = ..., isPseudoElement: bool = ..., /) -> CssDeclarationCollection:
        if parentDeclarations is ...:
            parentDeclarations = None
        if rootDeclarations is ...:
            rootDeclarations = None
        if isPseudoElement is ...:
            isPseudoElement = False

        computed_declarations = self.compute_declarations(declarations, parentDeclarations, rootDeclarations, isPseudoElement)
        return self.resolve_interdependency(computed_declarations)