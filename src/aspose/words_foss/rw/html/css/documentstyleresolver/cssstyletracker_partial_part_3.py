from __future__ import annotations
from aspose.foundation.base import debug
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css.rules.cssdeclaration import CssDeclaration
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscountermodifications import CssCounterModifications
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlelementinfo import HtmlElementInfo
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent import PseudoElementContent
    from aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelementinfo import PseudoElementInfo
    from aspose.words_foss.rw.html.css.documentstyleresolver.realelementinfo import RealElementInfo
else:
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    CssDeclarationCollection = _lazy_import(globals(), 'CssDeclarationCollection', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollection', 'CssDeclarationCollection')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    CssCounterModifications = _lazy_import(globals(), 'CssCounterModifications', 'aspose.words_foss.rw.html.css.documentstyleresolver.counter.csscountermodifications', 'CssCounterModifications')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    PseudoElementContent = _lazy_import(globals(), 'PseudoElementContent', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelement.pseudoelementcontent', 'PseudoElementContent')
    PseudoElementInfo = _lazy_import(globals(), 'PseudoElementInfo', 'aspose.words_foss.rw.html.css.documentstyleresolver.pseudoelementinfo', 'PseudoElementInfo')
    RealElementInfo = _lazy_import(globals(), 'RealElementInfo', 'aspose.words_foss.rw.html.css.documentstyleresolver.realelementinfo', 'RealElementInfo')


class CssStyleTracker_partial_part_3:

    def correct_style_of_images_inside_floating_parents(self, element: IHtmlElementProvider, declarations: CssDeclarationCollection) -> CssDeclarationCollection:

        result = declarations
        if declarations["float"] is None:
            parent_float_declaration = self.get_parent_with_only_child_float_declaration()
            if parent_float_declaration is not None:
                corrected_declarations = CssDeclarationCollectionBuilder(declarations)
                corrected_declarations.add(parent_float_declaration)
                result = corrected_declarations.get_declarations()

        return result

    @property
    def current_part(self) -> HtmlElementPart:
        info = self.get_element_info(0)
        return info.part if info is not None else HtmlElementPart.Element

    def get_all_page_declarations(self) -> CssDeclarationCollection:
        if self.is_empty:
            return CssDeclarationCollection.Empty

        page_name = self.element_declarations.get_identifier("page")

        suitable_rules = []
        for rule in self._CssStyleTracker__page_rules:
            if rule.selector.matches(page_name):
                suitable_rules.append(rule)
        if len(suitable_rules) == 0:
            return CssDeclarationCollection.Empty

        if not stringutil.has_chars(page_name) or len(suitable_rules) == 1:
            return self._CssStyleTracker__computed_declaration_resolver.resolve_to_computed(
                suitable_rules[0].declarations)

        # Here we have several suitable rules. Some rules are common (applied to all pages) and others are specific and are
        # applied only to pages that have the specified name.
        # We should combine the CSS declarations from common and specific rules.
        common_declarations = CssDeclarationCollectionBuilder()
        other_declarations = CssDeclarationCollectionBuilder()
        for rule in suitable_rules:
            if rule.selector.has_page_names():
                other_declarations.add_or_replace(rule.declarations)
            else:
                common_declarations.add_or_replace(rule.declarations)
        common_declarations.add_or_replace(other_declarations.get_declarations())

        return self._CssStyleTracker__computed_declaration_resolver.resolve_to_computed(
            common_declarations.get_declarations())

    def get_parent_with_only_child_float_declaration(self) -> CssDeclaration:
        elements = self._CssStyleTracker__elements
        # Discard `html` and `body` tags because they aren't affecting the floating.
        for i in range(len(elements) - 1, 1, -1):
            element_info = elements[i]
            # The ancestor must have the only child because floating should apply on a single shape.
            if len(element_info.Element.get_child_elements()) > 1:
                return None

            float_declaration = element_info.declarations["float"]
            if float_declaration is not None:
                return float_declaration
        return None

    def parent_element_display_type(self) -> CssDisplayType:
        parent_element_info = self.get_element_info(1)
        return (parent_element_info.DisplayType
                if parent_element_info is not None
                else CssDisplayType.None_)

    def parent_text_align(self) -> CssDeclaration:
        elements = self._CssStyleTracker__elements
        if len(elements) > 1:
            return elements[len(elements) - 2].declarations["text-align"]
        return None

    def pop_element(self) -> None:
        # If we forgot to switch the resolver back to the real HTML element before popping it, let's do it now.
        self.switch_to_part(HtmlElementPart.Element, False)

        self.pop_element_internal()

    def pop_element_internal(self) -> None:
        elements = self._CssStyleTracker__elements
        if not self.current_element.is_implicit:
            self.box_model.pop()

        self.recalculate_active_bidi_levels(self.current_element_info, False)

        # Pseudo-elements are not pushed to the CSS resolver because their declarations are resolved together with
        # declarations of main elements. That is why pseudo-elements are skipped from this step.
        if self.current_part == HtmlElementPart.Element:
            self._CssStyleTracker__css_resolver.pop_element()

        elements.pop()
        self._CssStyleTracker__attribute_resolver.pop_element()
        self._CssStyleTracker__text_decorations_stack.pop()
        self._CssStyleTracker__inline_border_stack.pop()
        self._CssStyleTracker__background_resolver.pop_background()
        self._CssStyleTracker__sup_sub_script_resolver.pop()
        self._CssStyleTracker__counters.decrease_nesting()

    def pop_implicit_element(self) -> None:
        if not self._CssStyleTracker__is_on_implicit_element:
            return

        # Remove the implicit element we might have inserted and restore the original HTML tree structure.
        self.pop_element()

        # If we were processing a real HTML element then we restore the tree by pushing that element as usual.
        if self._CssStyleTracker__return_to_element is not None:
            # This element has been processed already and we should block repeated update of counters.
            # Otherwise, counter values will be corrupted.
            self.push_element(self._CssStyleTracker__return_to_element, False)
        # If we were processing a pseudo-element, we restore the tree by switching to the part we were at.
        elif self._CssStyleTracker__return_to_part != HtmlElementPart.Element:
            # This element has been processed already and we should block repeated update of counters.
            # Otherwise, counter values will be corrupted.
            self.switch_to_part(self._CssStyleTracker__return_to_part, False)

        self._CssStyleTracker__is_on_implicit_element = False
        self._CssStyleTracker__return_to_element = None
        self._CssStyleTracker__return_to_part = HtmlElementPart.Element

    def push_element(self, element: IHtmlElementProvider, updateCounters: bool) -> None:
        # Counters are never updated for implicit (anonymous) elements, because there is no way to apply custom CSS styles
        # to such elements.
        if element.is_implicit:
            pass

        self._CssStyleTracker__css_resolver.push_element(element)
        declarations = self._CssStyleTracker__css_resolver.get_declarations()

        if element.element_name == "img":
            # WORDSNET-10651 Correct CSS style of an <img> inside an absolutely positioned <span>
            # to make the <img> absolutely positioned too.
            declarations = self.correct_style_of_images_inside_positioned_spans(element, declarations)

            # WORDSNET-21954 Apply floating to the image if it is the only child of one or more floating parent
            # containers.
            declarations = self.correct_style_of_images_inside_floating_parents(element, declarations)

        element_info = RealElementInfo(
            element,
            declarations,
            self._CssStyleTracker__css_resolver.get_declarations(HtmlElementPart.Before),
            self._CssStyleTracker__css_resolver.get_declarations(HtmlElementPart.After))
        self.push_element_internal(element_info)

        # Counters must be updated after the element is pushed.
        if updateCounters:
            self.update_counters(declarations)

        # This method pushes real HTML elements only, not pseudo-elements. It mustn't accidentally switch the resolver
        # to a pseudo-element.

    def push_element_internal(self, elementInfo: HtmlElementInfo) -> None:
        element = elementInfo.Element
        elements = self._CssStyleTracker__elements

        # It is a logical error to have an implicit element inside another implicit element.
        if len(elements) > 0:
            pass

        # Determine whether the element contains other elements or text nodes.
        elementInfo.HasChildren = (element.get_first_child_element() is not None) or (len(element.get_inner_text()) > 0)

        # Common info computing.
        elementInfo.IsBlockLevelElement = (
            self._CssStyleTracker__element_categorizer.is_block_level_element(element, elementInfo.declarations)
            or (element.element_name == "body"))
        elementInfo.DisplayType = self._CssStyleTracker__element_categorizer.get_display_type(elementInfo.declarations)

        elementInfo.ParentBlockElement = self.get_last_block_element_info()
        # Direction computing.
        if elementInfo.IsBlockLevelElement:
            elementInfo.BlockLevelDirection = cssutil.get_direction(elementInfo.declarations)
        elif elementInfo.ParentBlockElement is not None:
            elementInfo.BlockLevelDirection = cssutil.get_direction(elementInfo.ParentBlockElement.declarations)

        elementInfo.InlineLevelDirection = cssutil.get_direction(elementInfo.declarations)

        creates_html_block = self._CssStyleTracker__use_html_blocks and cssutil.creates_html_block(
            element.element_name,
            elementInfo.declarations,
            self._CssStyleTracker__resolve_formatting_as_ms_word)

        # Indents and spacings computing.
        if not element.is_implicit:
            parent_display_type = (CssDisplayType.None_
                                   if self.is_empty
                                   else self.current_element_info.DisplayType)
            self.box_model.push(elementInfo.Element, elementInfo.declarations, elementInfo.DisplayType,
                                parent_display_type, creates_html_block)

        # Display state computing.
        display_state = (self.element_display_state
                         if len(self._CssStyleTracker__elements) != 0
                         else HtmlElementDisplayState.Visible)

        if display_state != HtmlElementDisplayState.None_ and elementInfo.DisplayType == CssDisplayType.None_:
            display_state = HtmlElementDisplayState.None_
        if display_state != HtmlElementDisplayState.None_:
            visibility_declaration = elementInfo.declarations["visibility"]
            if visibility_declaration is not None:
                # The support for visibility:collapse is missing or partially incorrect in some modern browsers.
                # We ignore it too.
                if (visibility_declaration.value.equals(CssValue.hidden())
                        or visibility_declaration.value.equals(CssValue.collapse())):
                    display_state = HtmlElementDisplayState.Hidden
                elif visibility_declaration.value.equals(CssValue.visible()):
                    display_state = HtmlElementDisplayState.Visible
        elementInfo.DisplayState = display_state

        from aspose.words_foss.rw.html.css.documentstyleresolver.cssstyletracker import CssStyleTracker
        CssStyleTracker.read_element_size(elementInfo)

        self._CssStyleTracker__attribute_resolver.push_element(element, elementInfo.declarations)

        elements.append(elementInfo)

        self.recalculate_active_bidi_levels(self.current_element_info, True)

        # Text decoration computing.
        self.compute_current_text_decoration()

        self.compute_inline_border(creates_html_block)

        self._CssStyleTracker__background_resolver.push_background(self.current_element_info)

        self._CssStyleTracker__sup_sub_script_resolver.push(elementInfo)

        # Create a new counter nesting level for the element we've just pushed.
        self._CssStyleTracker__counters.increase_nesting()

    def push_implicit_div(self) -> None:
        if self._CssStyleTracker__is_on_implicit_element:
            return

        # HtmlReader can create new paragraphs during processing of non-paragraph elements like <div>, <td> or <span>.
        # We cannot apply CSS of such elements directly to model paragraphs, and we have to insert an implicit <p>
        # element in order to get correct CSS for paragraphs.
        if (not self.current_element.is_implicit) and (not self.is_mapped_to_paragraph_element()):
            self._CssStyleTracker__return_to_element = None
            self._CssStyleTracker__return_to_part = HtmlElementPart.Element

            if self.is_mapped_to_run_element():
                # We need to go back to the parent HTML element.
                # If we are processing a real HTML element then we go back by popping that element as usual.
                if self.current_part == HtmlElementPart.Element:
                    self._CssStyleTracker__return_to_element = self.current_element
                    self.pop_element()
                # If we are processing a pseudo-element, we go back by switching back to the main part
                # of the current element.
                else:
                    self._CssStyleTracker__return_to_part = self.current_part
                    self.switch_to_part(HtmlElementPart.Element, False)

            p_element = HtmlElementNode("p", True)
            # Counters are never updated for implicit elements.
            self.push_element(p_element, False)
            self._CssStyleTracker__is_on_implicit_element = True

    def push_implicit_span(self) -> None:
        if self._CssStyleTracker__is_on_implicit_element:
            return

        # WORDSNET-8856 We insert implicit (anonymous) span elements for text inside HTML blocks.
        # Code like <p style="...">Text</p> is processed as <p style="..."><span>Text</span></p>
        if (not self.current_element.is_implicit) and (not self.is_mapped_to_run_element()):
            span_element = HtmlElementNode("span", True)
            # Counters are never updated for implicit elements.
            self.push_element(span_element, False)
            self._CssStyleTracker__is_on_implicit_element = True
            self._CssStyleTracker__return_to_element = None
            self._CssStyleTracker__return_to_part = HtmlElementPart.Element

    def switch_to_part(self, part: HtmlElementPart, updateCounters: bool) -> bool:
        # Pseudo-elements other than ::before and ::after are not supported yet and their influence on CSS counters
        # hasn't been investigated. That is the reason why they are not allowed in this method.

        # Switch back from a pseudo-element to the main element if needed.
        if self.current_part != HtmlElementPart.Element:
            self.pop_element_internal()

        # Remember the real HTML element that the requested pseudo-element belongs to.
        real_element_info = self.current_element_info

        # Switch from the main element to the requested pseudo-element.
        if part != HtmlElementPart.Element:
            pseudo_element_declarations = self.current_element_info.get_declarations(part)

            content_declaration = pseudo_element_declarations["content"]
            content = (PseudoElementContent.parse(content_declaration.value)
                       if content_declaration is not None
                       else None)

            if content is not None:
                # Create a pseudo-element node.
                pseudo_element_node = HtmlElementNode("span", True)
                # Push the pseudo-element. The pseudo-element cannot have nested pseudo-elements.
                pseudo_element_info = PseudoElementInfo(pseudo_element_node, pseudo_element_declarations,
                                                        part, content)
                self.push_element_internal(pseudo_element_info)

                if self.element_display_state == HtmlElementDisplayState.None_:
                    # The pseudo-element is invisible and we cannot switch the resolver to it.
                    self.pop_element_internal()
                elif updateCounters:
                    # The resolver has been switched to the requested pseudo-element. The pseudo-element is visible
                    # and it may affect counters.
                    self.update_counters(pseudo_element_declarations)

                    # The pseudo-element is considered a child of the corresponding real element.
                    real_element_info.HasChildren = True

        return self.current_part == part

    def update_counters(self, elementDeclarations: CssDeclarationCollection) -> None:
        modifications = CssCounterModifications.parse(elementDeclarations)
        modifications.apply_to(self._CssStyleTracker__counters)