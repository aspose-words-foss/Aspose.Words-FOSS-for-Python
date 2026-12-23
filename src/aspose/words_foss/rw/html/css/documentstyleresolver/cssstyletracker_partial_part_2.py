from __future__ import annotations
import math

from aspose.words_foss.model.styles.styleidentifier import StyleIdentifier
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.bidi.bidilevel import BidiLevel
    from aspose.foundation.bidi.bidilevellist import BidiLevelList
    from aspose.words_foss.rw.html.cssblockflowdirection import CssBlockFlowDirection
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder import CssBorder
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollection import CssDeclarationCollection
    from aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder import CssDeclarationCollectionBuilder
    from aspose.words_foss.rw.html.css.cssdirection import CssDirection
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csstextdecoration import CssTextDecoration
    from aspose.words_foss.rw.html.css.cssunicodebidi import CssUnicodeBidi
    from aspose.words_foss.rw.html.css.rules.values.cssvalue import CssValue
    from aspose.words_foss.rw.html.css import cssutil
    from aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlabelinfo import GeneratedContentListLabelInfo
    from aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlabelinfocreator import GeneratedContentListLabelInfoCreator
    from aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlevelcounter import GeneratedContentListLevelCounter
    from aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontenttextbuilder import GeneratedContentTextBuilder
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.css.documentstyleresolver.htmlelementinfo import HtmlElementInfo
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.ihtmlelementprovider import IHtmlElementProvider
    from aspose.words_foss.model.text.linebreakclear import LineBreakClear
    from aspose.words_foss.model.drawing.sized import SizeD
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    BidiLevel = _lazy_import(globals(), 'BidiLevel', 'aspose.foundation.bidi.bidilevel', 'BidiLevel')
    BidiLevelList = _lazy_import(globals(), 'BidiLevelList', 'aspose.foundation.bidi.bidilevellist', 'BidiLevelList')
    CssBlockFlowDirection = _lazy_import(globals(), 'CssBlockFlowDirection', 'aspose.words_foss.rw.html.cssblockflowdirection', 'CssBlockFlowDirection')
    CssBorder = _lazy_import(globals(), 'CssBorder', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.cssborder', 'CssBorder')
    CssDeclarationCollectionBuilder = _lazy_import(globals(), 'CssDeclarationCollectionBuilder', 'aspose.words_foss.rw.html.css.rules.cssdeclarationcollectionbuilder', 'CssDeclarationCollectionBuilder')
    CssDirection = _lazy_import(globals(), 'CssDirection', 'aspose.words_foss.rw.html.css.cssdirection', 'CssDirection')
    CssTextDecoration = _lazy_import(globals(), 'CssTextDecoration', 'aspose.words_foss.rw.html.css.documentstyleresolver.styleconverters.csstextdecoration', 'CssTextDecoration')
    CssUnicodeBidi = _lazy_import(globals(), 'CssUnicodeBidi', 'aspose.words_foss.rw.html.css.cssunicodebidi', 'CssUnicodeBidi')
    CssValue = _lazy_import(globals(), 'CssValue', 'aspose.words_foss.rw.html.css.rules.values.cssvalue', 'CssValue')
    cssutil = _lazy_import(globals(), 'cssutil', 'aspose.words_foss.rw.html.css', 'cssutil')
    GeneratedContentListLabelInfoCreator = _lazy_import(globals(), 'GeneratedContentListLabelInfoCreator', 'aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlabelinfocreator', 'GeneratedContentListLabelInfoCreator')
    GeneratedContentListLevelCounter = _lazy_import(globals(), 'GeneratedContentListLevelCounter', 'aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontentlistlevelcounter', 'GeneratedContentListLevelCounter')
    GeneratedContentTextBuilder = _lazy_import(globals(), 'GeneratedContentTextBuilder', 'aspose.words_foss.rw.html.css.documentstyleresolver.generatedcontenttextbuilder', 'GeneratedContentTextBuilder')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    LineBreakClear = _lazy_import(globals(), 'LineBreakClear', 'aspose.words_foss.model.text.linebreakclear', 'LineBreakClear')
    SizeD = _lazy_import(globals(), 'SizeD', 'aspose.words_foss.model.drawing.sized', 'SizeD')


class CssStyleTracker_partial_part_2:
    @property
    def before_pseudo_element_declarations(self) -> CssDeclarationCollection:
        return self.current_element_info.get_declarations(HtmlElementPart.Before)

    def compute_current_text_decoration(self) -> None:
        if len(self._CssStyleTracker__text_decorations_stack) > 0 and self.current_element_info.declarations["float"] is None:
            text_decoration = self._CssStyleTracker__text_decorations_stack[-1]
        else:
            text_decoration = CssTextDecoration()
        # In MS Word, 'text-decoration: none' clears all propagated decorations.
        text_decoration = text_decoration.apply(self.current_element_info.declarations, self._CssStyleTracker__resolve_formatting_as_ms_word)
        self._CssStyleTracker__text_decorations_stack.append(text_decoration)

    def compute_inline_border(self, createsHtmlBlock: bool) -> None:
        # WORDSNET-21063 Discard the inline border for an element for which the HTML block was created.
        if self.current_element_info.IsBlockLevelElement or createsHtmlBlock:
            self._CssStyleTracker__inline_border_stack.append(CssBorder.empty())
        else:
            inline_border = CssBorder.create_box_border(self.current_element_info.declarations)
            if inline_border.is_undefined and len(self._CssStyleTracker__inline_border_stack) > 0:
                # In case no supported border is specified on this element, propagate the inline border from its parent.
                inline_border = self._CssStyleTracker__inline_border_stack[-1]
            self._CssStyleTracker__inline_border_stack.append(inline_border)

    def correct_style_of_images_inside_positioned_spans(self, element: IHtmlElementProvider, declarations: CssDeclarationCollection) -> CssDeclarationCollection:
        # The recognized constructions are:
        #
        #  <span style="position:absolute;..."><img src="..."></span>
        #
        # and
        #
        #  <span style="position:absolute;..."><a href="..."><img src="..."></a></span>
        #
        # Whitespace (but not meaningful text or other elements) is allowed between any of the elements.


        result = declarations
        parent_info = self.get_element_info(0)

        # An optional anchor element.
        if (parent_info is not None
                and parent_info.Element.element_name == "a"
                and parent_info.Element.has_only_one_child_element_with_optional_whitespace()):
            parent_info = self.get_element_info(1)

        # An absolutely positioned span element.
        if (parent_info is not None
                and parent_info.Element.element_name == "span"
                and parent_info.Element.has_only_one_child_element_with_optional_whitespace()):
            position_declaration = parent_info.declarations["position"]
            if position_declaration is not None and position_declaration.value.equals(CssValue.absolute()):
                corrected_declarations = CssDeclarationCollectionBuilder(declarations)
                corrected_declarations.add_if_not_null_and_not_exist(position_declaration)
                corrected_declarations.add_if_not_null_and_not_exist(parent_info.declarations["z-index"])
                corrected_declarations.add_if_not_null_and_not_exist(parent_info.declarations["margin-left"])
                corrected_declarations.add_if_not_null_and_not_exist(parent_info.declarations["margin-right"])
                corrected_declarations.add_if_not_null_and_not_exist(parent_info.declarations["margin-top"])
                corrected_declarations.add_if_not_null_and_not_exist(parent_info.declarations["left"])
                result = corrected_declarations.get_declarations()
        return result

    @property
    def current_element(self) -> IHtmlElementProvider:
        return self.current_element_info.Element

    @property
    def current_element_has_children(self) -> bool:
        return self.current_element_info.HasChildren

    @property
    def current_element_info(self) -> HtmlElementInfo:
        result = self.get_element_info(0)
        return result

    @property
    def element_declarations(self) -> CssDeclarationCollection:
        return self.current_element_info.get_declarations(HtmlElementPart.Element)

    @property
    def element_display_state(self) -> HtmlElementDisplayState:
        return self.current_element_info.DisplayState

    @property
    def element_display_type(self) -> CssDisplayType:
        return self.current_element_info.DisplayType

    def find_nearest_inline_overridable_parent_element(self) -> str:
        for depth in range(len(self._CssStyleTracker__elements)):
            element_info = self.get_element_info(depth)

            # Stop if we meet a block-level parent.
            if element_info is None or element_info.IsBlockLevelElement:
                return None

            # Recognized elements are:
            #  <a> with non-empty "href" attribute (maps to the "Hyperlink" style);
            #  <strong> (maps to the "Strong" style);
            #  <em> (maps to the "Emphasis" style).
            element = element_info.Element
            name = element.element_name
            if name == "a" and stringutil.has_chars(element.get_attribute_value("href")):
                return name
            elif name == "strong" or name == "em":
                return name

            # Elements with "class" attributes will have custom character styles applied.
            # That's why we stop searching if we meet such an element.
            classes = element.get_classes()
            if len(classes) > 0:
                return None
        return None

    def get_active_bidi_levels(self) -> BidiLevelList:
        return BidiLevelList(self._CssStyleTracker__active_bidi_levels.to_array())

    def get_block_flow_direction(self) -> CssBlockFlowDirection:
        writing_mode = self.element_declarations.get_identifier("writing-mode")
        return (cssutil.css_writing_mode_to_block_flow_direction(writing_mode)
                if writing_mode != ''
                else CssBlockFlowDirection.HorizontalTb)

    def get_counter_value(self, counterName: str) -> int:
        return self._CssStyleTracker__counters.get_value(counterName)

    def get_effective_parent_element_size(self) -> SizeD:
        for i in range(len(self._CssStyleTracker__elements) - 2, -1, -1):
            element_info = self._CssStyleTracker__elements[i]
            if element_info.EffectiveSize is not None:
                return element_info.EffectiveSize
        return None

    def get_element_info(self, depth: int) -> HtmlElementInfo:
        index = len(self._CssStyleTracker__elements) - depth - 1
        return (self._CssStyleTracker__elements[index]
                if 0 <= index < len(self._CssStyleTracker__elements)
                else None)

    def get_generated_content(self) -> str:
        content = self.current_element_info.generated_content
        if content is not None:
            # The current element is a pseudo-element but we need to see attributes of the main element
            # (the parent of the pseudo-element) in order to generate pseudo-element's text.
            main_element = self.get_element_info(1).Element
            return GeneratedContentTextBuilder.get_text(content, self._CssStyleTracker__counters, main_element)
        return ''

    def get_last_block_element_info(self) -> HtmlElementInfo:
        block_element_info = None
        if len(self._CssStyleTracker__elements) > 0:
            last_element_info = self._CssStyleTracker__elements[len(self._CssStyleTracker__elements) - 1]
            block_element_info = (last_element_info
                                  if last_element_info.IsBlockLevelElement
                                  else last_element_info.ParentBlockElement)
        return block_element_info

    def get_line_break_clear(self) -> LineBreakClear:
        clear_property_value = self.element_declarations.get_identifier("clear").lower()
        if clear_property_value == "left":
            return LineBreakClear.Left
        elif clear_property_value == "right":
            return LineBreakClear.Right
        elif clear_property_value == "both":
            return LineBreakClear.All
        else:
            # Ignore unknown values.
            return LineBreakClear.None_

    def get_list_label_info(self, skipListLevelsCount: int, currentListLevelNumber: int) -> GeneratedContentListLabelInfo:
        content = self.current_element_info.generated_content
        if content is not None:
            # The current element is a pseudo-element but we need to see attributes of the main element
            # (the parent of the pseudo-element) in order to generate pseudo-element's text.
            main_element = self.get_element_info(1).Element
            return GeneratedContentListLabelInfoCreator.get_list_label_info(
                content,
                self._CssStyleTracker__counters,
                main_element,
                skipListLevelsCount,
                currentListLevelNumber)
        return None

    def get_list_level_count(self) -> int:
        content = self.current_element_info.generated_content
        if content is not None:
            # The current element is a pseudo-element but we need to see attributes of the main element
            # (the parent of the pseudo-element) in order to generate pseudo-element's text.
            main_element = self.get_element_info(1).Element
            return GeneratedContentListLevelCounter.get_list_level_count(content, self._CssStyleTracker__counters, main_element)
        return 0

    def get_predefined_style_declarations(self, styleIdentifier: StyleIdentifier) -> CssDeclarationCollection:
        return self._CssStyleTracker__predefined_style_declarations[int(styleIdentifier)]

    @property
    def inline_border(self) -> CssBorder:
        return self._CssStyleTracker__inline_border_stack[-1]

    def is_block_level_element(self) -> bool:
        return self.current_element_info.IsBlockLevelElement

    def is_block_rtl(self) -> bool:
        return self.current_element_info.BlockLevelDirection == CssDirection.Rtl

    @property
    def is_empty(self) -> bool:
        return len(self._CssStyleTracker__elements) == 0

    @staticmethod
    def is_mapped_to_para_or_run_element(element: IHtmlElementProvider) -> bool:
        return element.element_name in (
            "div", "li", "p", "h1", "h2", "h3", "h4", "h5", "h6", "center", "pre", "blockquote",
            "a", "b", "big", "em", "i", "s", "small", "strike", "strong", "sub", "sup", "tt", "u",
            "span", "font",
        )

    def is_mapped_to_paragraph_element(self) -> bool:
        return self.is_mapped_to_para_or_run_element(self.current_element) and self.is_block_level_element()

    def is_mapped_to_run_element(self) -> bool:
        return self.is_mapped_to_para_or_run_element(self.current_element) and not self.is_block_level_element()

    def is_preformatted(self) -> bool:
        white_space_declaration = self.element_declarations["white-space"]
        return white_space_declaration is not None and white_space_declaration.value.equals(CssValue.pre())

    def is_preformatted_with_line(self) -> bool:
        white_space_declaration = self.element_declarations["white-space"]
        return white_space_declaration is not None and white_space_declaration.value.equals(CssValue.pre_line())

    def is_preformatted_with_wrap(self) -> bool:
        white_space_declaration = self.element_declarations["white-space"]
        return white_space_declaration is not None and white_space_declaration.value.equals(CssValue.pre_wrap())

    def parent_element_is_block_level(self) -> bool:
        parent_element_info = self.get_element_info(1)
        return parent_element_info is not None and parent_element_info.IsBlockLevelElement

    @staticmethod
    def read_element_size(elementInfo: HtmlElementInfo) -> None:
        def math_max(val1: float, val2: float) -> float:
            # System.Math.Max: a NaN wins, and -0.0 is less than 0.0.
            if val1 > val2:
                return val1
            if math.isnan(val1):
                return val1
            if val1 == val2:
                return val2 if math.copysign(1.0, val1) < 0 else val1
            return val2

        width = elementInfo.declarations.get_length("width")
        min_width = elementInfo.declarations.get_length("min-width")
        height = elementInfo.declarations.get_length("height")
        min_height = elementInfo.declarations.get_length("min-height")

        effective_width = math_max(min_width, width)
        effective_height = math_max(min_height, height)

        if not mathutil.is_min_value(effective_width) and not mathutil.is_min_value(effective_height):
            elementInfo.EffectiveSize = SizeD(effective_width, effective_height)

    def recalculate_active_bidi_levels(self, elementInfo: HtmlElementInfo, isAdded: bool) -> None:
        unicode_bidi = cssutil.get_unicode_bidi(elementInfo.declarations, elementInfo.IsBlockLevelElement)
        if unicode_bidi == CssUnicodeBidi.Embed:
            if isAdded:
                if elementInfo.InlineLevelDirection == CssDirection.Rtl:
                    self._CssStyleTracker__active_bidi_levels.add(int(BidiLevel.EmbedRtl))
                else:
                    self._CssStyleTracker__active_bidi_levels.add(int(BidiLevel.EmbedLtr))
            else:
                self._CssStyleTracker__active_bidi_levels.remove_at(self._CssStyleTracker__active_bidi_levels.count - 1)

    @property
    def text_decoration(self) -> CssTextDecoration:
        return self._CssStyleTracker__text_decorations_stack[-1]