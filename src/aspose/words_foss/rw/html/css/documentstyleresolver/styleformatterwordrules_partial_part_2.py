from __future__ import annotations
from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from aspose.words_foss.model.styles.styletype import StyleType
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css.rules.selectors.cssclassselector import CssClassSelector
    from aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector import CssCompoundSelector
    from aspose.words_foss.rw.html.css.csscomputeddeclarationresolver import CssComputedDeclarationResolver
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.selectors.csstypeselector import CssTypeSelector
    from aspose.words_foss.model.text.font import Font
    from aspose.words_foss.model.text.paragraphformat import ParagraphFormat
    from aspose.words_foss.model.styles.style import Style
else:
    CssClassSelector = _lazy_import(globals(), 'CssClassSelector', 'aspose.words_foss.rw.html.css.rules.selectors.cssclassselector', 'CssClassSelector')
    CssCompoundSelector = _lazy_import(globals(), 'CssCompoundSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csscompoundselector', 'CssCompoundSelector')
    CssComputedDeclarationResolver = _lazy_import(globals(), 'CssComputedDeclarationResolver', 'aspose.words_foss.rw.html.css.csscomputeddeclarationresolver', 'CssComputedDeclarationResolver')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssTypeSelector = _lazy_import(globals(), 'CssTypeSelector', 'aspose.words_foss.rw.html.css.rules.selectors.csstypeselector', 'CssTypeSelector')
    Font = _lazy_import(globals(), 'Font', 'aspose.words_foss.model.text.font', 'Font')
    ParagraphFormat = _lazy_import(globals(), 'ParagraphFormat', 'aspose.words_foss.model.text.paragraphformat', 'ParagraphFormat')


class StyleFormatterWordRules_partial_part_2:
    @staticmethod
    def element_name_to_character_style_identifier(elementName: str) -> StyleIdentifier:
        if elementName == "a":
            return StyleIdentifier.Hyperlink
        if elementName == "em":
            return StyleIdentifier.Emphasis
        if elementName == "strong":
            return StyleIdentifier.Strong
        return StyleIdentifier.Nil

    def get_character_style(self) -> Style:
        # In MS Word, there are built-in character styles for certain elements.
        element = self._css_style_tracker.current_element
        style_identifier_by_name = self.element_name_to_character_style_identifier(element.element_name)
        if style_identifier_by_name != StyleIdentifier.Nil:
            return self.get_and_format_style(style_identifier_by_name, CssDeclarationCollection.Empty)

        # MS Word creates character styles from CSS class names only for "span" elements.
        if element.element_name == "span":
            classes = element.get_classes()
            if len(classes) > 0:
                # MS Word doesn't support multiple class names like <span class="c1 c2">.
                class_name = classes[0]
                style_from_class = self.get_and_format_style(
                    class_name, StyleType.Character, CssDeclarationCollection.Empty)

                # It's possible that the style specified by the class name is not a character style
                # and cannot be applied.
                if style_from_class is None:
                    return None

                # MS Word applies run properties from '.class' selectors to character styles
                # created by class name.
                for css_rule in self._css_style_tracker.document_style_rules:
                    for selector in css_rule.selectors:
                        # Class name selectors like ".someclass"
                        selector_as_class = selector if isinstance(selector, CssClassSelector) else None
                        if selector_as_class is not None and selector_as_class.class_name == classes[0]:
                            self.apply_additional_formatting(style_from_class, css_rule.declarations)

                return style_from_class

        # In MS Word, if inline element doesn't have its own style it inherits style from parent span element.
        parent_character_style = self.get_parent_character_style()
        if parent_character_style is not None:
            return parent_character_style
        return self.get_and_format_style(StyleIdentifier.DefaultParagraphFont, CssDeclarationCollection.Empty)

    def get_model_style(self, styleType: StyleType) -> Style:
        if styleType == StyleType.Paragraph:
            return self.get_paragraph_style()
        if styleType == StyleType.Character:
            return self.get_character_style()
        return None

    def get_paragraph_style(self) -> Style:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules import StyleFormatterWordRules

        element = self._css_style_tracker.current_element

        heading_style_identifier = StyleFormatterWordRules.element_name_to_heading_style_identifier(
            element.element_name)
        if heading_style_identifier != StyleIdentifier.Nil:
            return self.get_and_format_style(heading_style_identifier, CssDeclarationCollection.Empty)

        # In most cases, imported <p> elements are formatted using the "Normal (Web)" style.
        #
        # Implicit <p> elements don't exist in the source HTML, so MS Word doesn't apply 'Normal (Web)' to them.
        #
        # WORDSNET-21335 When importing an AltChunk, MS Word applies the "Normal (Web)" style to text that
        # is inside a paragraph element in HTML and the "Normal" style to text that is outside HTML paragraphs
        # (is inside the HTML body or a table cell). In order to mimic this behavior, we apply the "Normal" style
        # to empty paragraphs and, as a result, to out-of-paragraph text that follows them.
        # Note that CurrentElementHasChildren may return "false" here in case a <p> element contains nothing
        # but an ::after pseudo-element. However, since MS Word doesn't support pseudo-elements, it also considers
        # such HTML paragraphs as containing no children.
        if (element.element_name == "p"
                and not element.is_implicit
                and self._css_style_tracker.current_element_has_children):
            classes = element.get_classes()
            if len(classes) > 0:
                class_name = classes[0]

                # WORDSNET-17035 "MsoNormal" class name has special meaning for MS Word: it is an alias for the
                # "Normal" paragraph style. <p> elements with the "MsoNormal" class are formatted using the
                # "Normal" style (not the "Web" version).
                if class_name.upper() == StyleFormatterWordRules._StyleFormatterWordRules__mso_normal_class_name.upper():
                    return self.get_and_format_style(StyleIdentifier.Normal, CssDeclarationCollection.Empty)

                return self.get_and_format_style(class_name, StyleType.Paragraph, CssDeclarationCollection.Empty)

            return self.get_and_format_style(StyleIdentifier.NormalWeb, CssDeclarationCollection.Empty)

        return self.get_and_format_style(StyleIdentifier.Normal, CssDeclarationCollection.Empty)

    @property
    def style_without_declarations(self) -> Style:
        return None

    def update_predefined_styles(self) -> None:
        from aspose.words_foss.rw.html.css.documentstyleresolver.styleformatterwordrules import StyleFormatterWordRules

        # Get default run properties from 'p' and 'span' selectors.
        for css_rule in self._css_style_tracker.document_style_rules:
            for selector in css_rule.selectors:
                # For each of 'p' selectors.
                selector_as_type = selector if isinstance(selector, CssTypeSelector) else None
                if selector_as_type is None:
                    continue

                # Get paragraph properties from declarations.
                if selector_as_type.element_name == "p":
                    self._paragraph_formatter.format(
                        ParagraphFormat(self._StyleFormatterWordRules__para_pr_from_paragraph_selector,
                                        self._document.styles),
                        css_rule.declarations)

                # Get run properties from declarations.
                if selector_as_type.element_name == "p":
                    run_pr = self._StyleFormatterWordRules__run_pr_from_paragraph_selector
                    style_type = StyleType.Paragraph
                elif selector_as_type.element_name == "span":
                    run_pr = self._StyleFormatterWordRules__run_pr_from_span_selector
                    style_type = StyleType.Character
                else:
                    continue
                self._font_formatter.format(Font(run_pr, self._document), style_type, css_rule.declarations)

        resolver = CssComputedDeclarationResolver(True)

        # Create styles from selectors.
        for css_rule in self._css_style_tracker.document_style_rules:
            # WORDSNET-24917 Resolves specified CSS declarations for computing during updating the predefined styles.
            computed_rule_declarations = resolver.resolve_to_computed(css_rule.declarations)

            for selector in css_rule.selectors:
                # Element name selectors "h1".."h6"
                selector_as_type = selector if isinstance(selector, CssTypeSelector) else None
                if selector_as_type is not None:
                    style_identifier = StyleFormatterWordRules.element_name_to_heading_style_identifier(
                        selector_as_type.element_name)
                    if style_identifier != StyleIdentifier.Nil:
                        self.get_and_format_style(style_identifier, computed_rule_declarations)
                    continue

                # Class name selectors like ".someclass"
                # MS Word discards CSS classes that have no declarations or are marked as "export-only".
                # Note that the "msochpdefault" style is formatted elsewhere.
                selector_as_class = selector if isinstance(selector, CssClassSelector) else None
                if (selector_as_class is not None
                        and computed_rule_declarations.count > 0
                        and not computed_rule_declarations.contains_identifier("mso-style-type", "export-only")
                        and selector_as_class.class_name.upper()
                        != StyleFormatterWordRules._StyleFormatterWordRules__mso_chp_default_class_name.upper()):
                    self.get_and_format_style(
                        selector_as_class.class_name, StyleType.Paragraph, computed_rule_declarations)
                    continue

                # Element name + class name selectors like "p.someclass"
                selector_as_type_and_class = selector if isinstance(selector, CssCompoundSelector) else None
                if selector_as_type_and_class is not None:
                    head = selector_as_type_and_class.head
                    tail = selector_as_type_and_class.tail
                    head_as_type = head if isinstance(head, CssTypeSelector) else None
                    tail_as_class = tail if isinstance(tail, CssClassSelector) else None
                    if head_as_type is not None and tail_as_class is not None:
                        style_type = (StyleType.Character
                                      if head_as_type.element_name == "span"
                                      else StyleType.Paragraph)
                        self.get_and_format_style(tail_as_class.class_name, style_type, computed_rule_declarations)