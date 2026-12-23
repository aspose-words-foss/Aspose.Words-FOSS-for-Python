from __future__ import annotations

from typing import TYPE_CHECKING

from aspose.words_foss.model.styles.styletype import StyleType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssdocumentstylenames
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.model.styles import styleindex
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.selectors.cssclassselector import CssClassSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector import CssCompoundSelector
    from aspose.words_foss.rw.html.css.rules.values.cssstringvalue import CssStringValue
    from aspose.words_foss.rw.html.css.rules.selectors.csstypeselector import CssTypeSelector
else:
    cssdocumentstylenames = _lazy_import(globals(), 'cssdocumentstylenames', 'aspose.words_foss.rw.html.css', 'cssdocumentstylenames')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssClassSelector = _lazy_import(globals(), 'CssClassSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssclassselector', 'CssClassSelector')
    CssCompoundSelector = _lazy_import(globals(), 'CssCompoundSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector', 'CssCompoundSelector')
    CssStringValue = _lazy_import(globals(), 'CssStringValue', 'aspose.words_foss.rw.html.css.rules.values.cssstringvalue', 'CssStringValue')
    CssTypeSelector = _lazy_import(globals(), 'CssTypeSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csstypeselector', 'CssTypeSelector')

if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.selectors.cssselector import CssSelector
    from aspose.words_foss.model.styles.style import Style


class StyleFormatterHtmlRules_partial_part_1:
    @staticmethod
    def add_aliases(style: Style, declarations: CssDeclarationCollection) -> None:
        style_aliases_declaration = declarations[htmlconstants.StyleAliases]
        if style_aliases_declaration is None:
            return

        # Alias list is a sequence of string values.
        alias_values = style_aliases_declaration.value
        for i in range(alias_values.count):
            item = alias_values[i]
            if isinstance(item, CssStringValue):
                alias = item.value
                # MS Word combines style name and all aliases into a single comma-separated string. As a result,
                # aliases cannot contain comma characters.
                if stringutil.has_chars(alias) and (',' not in alias):
                    style.add_alias(item.value)

    def format(self, style: Style, declarations: CssDeclarationCollection) -> None:
        if (style.type_ != StyleType.Paragraph) and (style.type_ != StyleType.Character):
            return

        declarations.debug_check_all_computed()
        if style.type_ == StyleType.Paragraph:
            self._paragraph_formatter.format(style.paragraph_format, declarations)
        self._font_formatter.format(style.font, style.type_, declarations)

        self.add_aliases(style, declarations)

    def get_base_style_istd(self, style: Style, selector: CssSelector, declarations: CssDeclarationCollection) -> int:
        if style.type_ == StyleType.Table:
            return styleindex.TableNormal

        parent_style_declaration = declarations[htmlconstants.StyleParent]
        if parent_style_declaration is not None:
            parent_style_identifier = cssdocumentstylenames.css_style_name_to_style_identifier(
                parent_style_declaration.value)
            if cssdocumentstylenames.validate_style_type(parent_style_identifier, style.type_):
                base_style = style.styles.get_by_sti(parent_style_identifier, False)
                if base_style is not None:
                    return base_style.istd

        if isinstance(selector, CssCompoundSelector):
            compound_selector = selector
            # Style of a selector like element1.class1 should be based on the element1 style.
            if (isinstance(compound_selector.head, CssTypeSelector)
                    and isinstance(compound_selector.tail, CssClassSelector)):
                base_style = self.get_style_by_selector(compound_selector.head, style.type_)
                if base_style is not None:
                    return base_style.istd

        return self.get_default_style_istd(style.type_)

    def get_model_style(self, styleType: StyleType) -> Style:
        self._StyleFormatterHtmlRules__style_without_declarations = None

        style_name_declaration = self._css_style_tracker.element_declarations[htmlconstants.StyleName]
        if style_name_declaration is not None:
            style_by_style_name = self.get_style_by_style_name_declaration(style_name_declaration, styleType)
            if style_by_style_name is not None:
                return style_by_style_name

        preferable_selector = None
        for selector in self._css_style_tracker.current_element_selectors:
            if (preferable_selector is None) or (
                    selector.specificity.compare_to(preferable_selector.specificity) == 1):
                preferable_selector = selector
        if preferable_selector is not None:
            return self.get_style_by_selector(preferable_selector, styleType)

        current_element = self._css_style_tracker.current_element
        element_name = current_element.element_name
        class_value = current_element.get_attribute_value("class", "")
        if ((element_name == "p") or (element_name == "span") or (element_name == "table")) and (class_value != ""):
            style = self.get_style_by_class_attribute(class_value, styleType)
            self._StyleFormatterHtmlRules__style_without_declarations = style
            return style

        href_attribute_value = current_element.get_attribute_value("href")
        return self.get_style_by_element(current_element, href_attribute_value, styleType)

    def get_style_by_class_attribute(self, classAttributeValue: str, styleType: StyleType) -> Style:
        style_name = classAttributeValue

        # Try to find an existing style.
        style = self._document.styles[style_name]
        if (style is not None) and (style.type_ != styleType):
            style_name = f"{style_name} {self.get_style_type_name(styleType)}"
            style = self._document.styles[style_name]
        if (style is not None) and (style.type_ != styleType):
            style = None

        if style is not None:
            return style
        return self.create_new_style(style_name, styleType)

    def get_style_by_selector(self, selector: CssSelector, styleType: StyleType) -> Style:
        style = self._StyleFormatterHtmlRules__selector_style_cache.get_style(selector, styleType)
        if style is None:
            style = self.get_style_by_selector_uncached(selector, styleType)
            self._StyleFormatterHtmlRules__selector_style_cache.add_style(selector, styleType, style)

        # A value returned from cache may be a substituted null style.
        if self._StyleFormatterHtmlRules__selector_style_cache.is_null_substitute(style):
            style = None

        return style

    def get_style_by_selector_uncached(self, selector: CssSelector, styleType: StyleType) -> Style:
        existing_style = self.get_predefined_style(selector, styleType)
        if existing_style is not None:
            return existing_style

        preferred_style_name = None

        selector_declarations = self._css_style_tracker.get_selector_declarations(selector)
        if selector_declarations is not None:
            style_name_declaration = selector_declarations[htmlconstants.StyleName]
            if style_name_declaration is not None:
                preferred_style_name = selector_declarations.get_string(htmlconstants.StyleName)

        # WORDSNET-21412 If possible, we save names of character styles as class names of "span.class" selectors.
        # Here we try to restore such names.
        if (not stringutil.has_chars(preferred_style_name)) and (styleType == StyleType.Character):
            preferred_style_name = self.parse_span_class_selector(selector)

        if not stringutil.has_chars(preferred_style_name):
            preferred_style_name = selector.get_preferable_style_name()

        # Try to find an existing style.
        existing_style = self._document.styles[preferred_style_name]
        if (existing_style is not None) and (existing_style.type_ != styleType):
            # The type of the existing style doesn't match the requested type and the style cannot be reused.
            # We have to modify the name of imported style.
            preferred_style_name = f"{preferred_style_name} {self.get_style_type_name(styleType)}"
            existing_style = None

        if selector_declarations is None:
            istd = self.get_default_style_istd(styleType)
            if istd != styleindex.Nil:
                return self._document.styles.get_by_istd(istd, True)
            return None

        # In case the selector has no declarations we try to reuse an existing style as if there were no selector.
        if (selector_declarations.count == 0) and (existing_style is not None):
            return existing_style

        # We always create a new style first. We need a new style in order to compare its formatting to formatting
        # of styles imported before and decide whether we could reuse an existing style. If we decide to reuse,
        # the new style is removed.
        new_style = self.create_new_style(preferred_style_name, styleType)

        # Style creation will fail if there are too many styles in the document.
        if new_style is None:
            return None

        new_style.based_on_istd = self.get_base_style_istd(new_style, selector, selector_declarations)
        self.format(new_style, selector_declarations)

        # Compare formatting of imported and existing styles and decide if we can reuse an existing style.
        # Search for a custom (not built-in) style that is equal to the newly created one.
        # Skip the new style that we've just created. Skip built-in styles.
        existing_style_name = preferred_style_name
        i = 0
        reusable_style = None
        while True:
            reusable_style = self._document.styles.get_by_name(existing_style_name, False)

            # It is important that the style names generated here match unique style names that are generated when
            # new styles are created.
            existing_style_name = f"{preferred_style_name}_{i}"
            i += 1

            if reusable_style is None:
                break
            if not (reusable_style is new_style or reusable_style.built_in or not reusable_style.equals(new_style)):
                break

        # An existing user-defined style can be reused.
        if reusable_style is not None:
            # So the new style is not needed.
            self._document.styles.remove_core(new_style)
            return reusable_style

        # No reusable existing style is found, so we return the newly created style.
        return new_style

    def get_style_by_style_name_declaration(self, styleNameDeclaration: CssDeclaration, styleType: StyleType) -> Style:
        style_identifier = cssdocumentstylenames.css_style_name_to_style_identifier(
            styleNameDeclaration.value)
        # The type of the specified style must match the requested style type.
        if cssdocumentstylenames.validate_style_type(style_identifier, styleType):
            return self._document.styles.get_by_sti(style_identifier, True)
        return None

    @staticmethod
    def get_style_type_name(styleType: StyleType) -> str:
        if styleType == StyleType.Paragraph:
            return "Paragraph"
        if styleType == StyleType.Character:
            return "Character"
        if styleType == StyleType.Table:
            return "Table"
        return ""

    @staticmethod
    def parse_span_class_selector(selector: CssSelector) -> str:
        compound_selector = selector if isinstance(selector, CssCompoundSelector) else None
        if compound_selector is None:
            return None

        head = compound_selector.head if isinstance(compound_selector.head, CssTypeSelector) else None
        if (head is None) or (head.element_name != "span"):
            return None

        tail = compound_selector.tail if isinstance(compound_selector.tail, CssClassSelector) else None
        if tail is None:
            return None

        return tail.class_name