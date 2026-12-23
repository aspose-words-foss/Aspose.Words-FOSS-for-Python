from __future__ import annotations

from typing import TYPE_CHECKING, overload


from aspose.words_foss.model.fields.fieldparagraphfinder import FieldParagraphFinder
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.paragraph import Paragraph
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.formatting import fontattr
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.styles import styleindex
    from aspose.words_foss.model.fields.fieldcode.translation import stylenametranslator
    from aspose.words_foss.model.formatting.attrcollection import AttrCollection
    from aspose.words_foss.model.fields.field import Field
    from aspose.words_foss.model.text.iinline import IInline
    from aspose.words_foss.model.nodes.nodecollection import NodeCollection
    from aspose.words_foss.model.styles.style import Style
    from aspose.words_foss.model.styles.stylecollection import StyleCollection
    from aspose.words_foss.model.fields.fields.linksandreferences.stylesearchresult import StyleSearchResult
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    fontattr = _lazy_import(globals(), 'fontattr', 'aspose.words_foss.model.formatting', 'fontattr')
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    styleindex = _lazy_import(globals(), 'styleindex', 'aspose.words_foss.model.styles', 'styleindex')
    stylenametranslator = _lazy_import(globals(), 'stylenametranslator', 'aspose.words_foss.model.fields.fieldcode.translation', 'stylenametranslator')
    StyleSearchResult = _lazy_import(globals(), 'StyleSearchResult', 'aspose.words_foss.model.fields.fields.linksandreferences.stylesearchresult', 'StyleSearchResult')

if TYPE_CHECKING:
    from aspose.words_foss.model.fields.fields.linksandreferences.fieldstyleref import FieldStyleRef


class StyleFinder(FieldParagraphFinder):
    def __init__(self, styleName: str, styles: StyleCollection) -> None:
        super().__init__()

        self.__styles = styles

        self.__style_name = styleName
        self.__invariant_style_name = stylenametranslator.get_invariant_style_name(styleName)

        self.__case_sensitive_cache = {}
        self.__is_forward_direction = False
        self.__result = None

        separator = str(formatterpal.get_list_separator_current())
        if separator == '':
            # string.Split with an empty separator returns the whole string as the sole value.
            parts = [styleName] if styleName != '' else []
        else:
            parts = [p for p in styleName.split(separator) if p != '']
        self.__style_name_parts = parts
        self.__invariant_style_name_parts = [
            stylenametranslator.get_invariant_style_name(part) for part in parts
        ]

        self.__istd = formatterpal.try_parse_int(styleName)

    def compare_inline_style(self, inline: IInline) -> bool:
        return self.compare_style(inline.run_pr_i_inline, False)

    def compare_paragraph_break_style(self, paragraph: Paragraph) -> bool:
        return self.compare_style(paragraph.paragraph_break_run_pr, False)

    def compare_paragraph_style(self, paragraph: Paragraph) -> bool:
        return self.is_paragraph_acceptable(paragraph) and self.compare_style(paragraph.para_pr, True)

    @overload
    def compare_style(self, attrs: AttrCollection, isParaPr: bool, /) -> bool: ...
    @overload
    def compare_style(self, style: Style, /) -> bool: ...
    def compare_style(self, attrs: AttrCollection | Style, isParaPr: bool = ..., /) -> bool:
        if isParaPr is ...:
            style = attrs
            if self.compare_with_style_name(style.name):
                return True

            # WORDSNET-9885 Search for style by name that includes the alias.
            if self.compare_with_style_name(style.get_name_with_aliases()):
                return True

            # WORDSNET-9953 Search for style by styles aliases.
            for alias in style.get_aliases_internal():
                if self.compare_with_style_name(alias):
                    return True

            return self.compare_style_parts(style)

        # WORDSNET-7376 Look for style by name or by index.
        key = paraattr.Istd if isParaPr else fontattr.Istd
        istd = int(attrs.fetch_attr(key))
        if self.__istd != -2147483648:
            return self.__istd == istd

        default_istd = styleindex.Normal if isParaPr else styleindex.DefaultParagraphFont
        found_style = self.__styles.fetch_by_istd(istd, default_istd)
        return self.compare_style(found_style)

    def compare_style_parts(self, style: Style) -> bool:
        style_aliases = style.get_aliases_internal()
        style_name = style.name

        for i in range(len(self.__style_name_parts)):
            style_name_part = self.__style_name_parts[i]
            invariant_style_name_part = self.__invariant_style_name_parts[i]

            if self.compare_with_style_name(style_name, style_name_part, invariant_style_name_part):
                continue

            if self.compare_with_style_name(style_aliases, style_name_part, invariant_style_name_part):
                continue

            return False

        return True

    @overload
    def compare_with_style_name(self, value: str, /) -> bool: ...
    @overload
    def compare_with_style_name(self, value: str, styleName: str, invariantStyleName: str, /) -> bool: ...
    @overload
    def compare_with_style_name(self, values: list[str], styleName: str, invariantStyleName: str, /) -> bool: ...
    def compare_with_style_name(self, value: str | list[str], styleName: str = ..., invariantStyleName: str = ..., /) -> bool:
        if styleName is ...:
            return self.compare_with_style_name(value, self.__style_name, self.__invariant_style_name)

        if isinstance(value, (list, tuple)):
            for item in value:
                if self.compare_with_style_name(item, styleName, invariantStyleName):
                    return True
            return False

        return (self.compare_with_style_name_case_sensitive_aware(value, styleName)
                or self.compare_with_style_name_case_sensitive_aware(value, invariantStyleName))

    def compare_with_style_name_case_sensitive_aware(self, value: str, styleName: str) -> bool:
        if styleName is None:
            return False

        if self.require_case_sensitive_comparison(styleName):
            return value == styleName
        return stringutil.equals_ignore_case(value, styleName)

    def confirm_paragraph(self, candidateParagraph: Paragraph) -> Paragraph:
        if candidateParagraph is None:
            return None

        self.__result = self.find_style_in_paragraph(candidateParagraph)

        return self.__result.paragraph if self.__result is not None else None

    @overload
    @staticmethod
    def find_style(field: 'FieldStyleRef', styleName: str, /) -> StyleSearchResult: ...
    @overload
    @staticmethod
    def find_style(self, field: 'FieldStyleRef', /) -> StyleSearchResult: ...
    @staticmethod
    def find_style(field: 'FieldStyleRef', styleName: str = ..., /) -> StyleSearchResult:
        if isinstance(field, StyleFinder):
            # Instance overload: the first argument is the finder, the second is the field.
            finder = field
            style_ref = styleName
            if style_ref.is_in_header_footer:
                finder.find_style_header_footer(style_ref)
            else:
                finder.find_style_main_text(style_ref)

            return finder.__result

        # Ensure that the field is being updated.

        finder = StyleFinder(styleName, field.document.styles)
        return StyleFinder.find_style(finder, field)

    def find_style_header_footer(self, field: 'FieldStyleRef') -> None:
        # WORDSNET-12038 Searches paragraph in backward direction, if \l switch specified.
        self.__is_forward_direction = not field.search_from_bottom

        self.find_paragraph_header_footer(field)

    def find_style_in_paragraph(self, paragraph: Paragraph) -> StyleSearchResult:
        # MS Word considers only main text paragraphs.
        if paragraph.get_ancestor(NodeType.Body) is None:
            return None

        if self.compare_paragraph_style(paragraph):
            return StyleSearchResult.create_whole_paragraph_result(paragraph, self.__is_forward_direction)

        # Try to find runs with specified style.
        start_index = -1
        end_index = -1

        # We should start from a paragraph break, if we are moving backward.
        is_paragraph_break_style_applied = (not self.__is_forward_direction
                                            and self.compare_paragraph_break_style(paragraph))
        is_paragraph_break_included = (is_paragraph_break_style_applied
                                       and StyleFinder.is_paragraph_break_included(paragraph))

        # This only enumerates inlines that are immediate children of the paragraph.
        inlines = StyleFinder.get_paragraph_inlines(paragraph)
        inlines_count = inlines.count
        for i in range(inlines_count):
            current_index = i if self.__is_forward_direction else (inlines_count - 1 - i)
            inline = inlines[current_index]

            if self.compare_inline_style(inline):
                end_index = current_index
                if start_index < 0:
                    start_index = current_index
            elif start_index >= 0 or is_paragraph_break_included:
                # The style differs and something has been captured: complete the inline index range.
                break

        # A paragraph break is considered after all inlines, if we are moving forward.
        if self.__is_forward_direction:
            # A paragraph break can be included only if no inline has been captured
            # or the last paragraph inline has been captured.
            max_index = max(start_index, end_index)
            can_include_paragraph_break = (max_index < 0) or (max_index == inlines_count - 1)
            is_paragraph_break_style_applied = (can_include_paragraph_break
                                                and self.compare_paragraph_break_style(paragraph))
            is_paragraph_break_included = (is_paragraph_break_style_applied
                                           and StyleFinder.is_paragraph_break_included(paragraph))

        return StyleSearchResult.create_if_needed(
            paragraph, start_index, end_index, self.__is_forward_direction,
            is_paragraph_break_included, is_paragraph_break_style_applied)

    @overload
    def find_style_main_text(self, field: Field, /) -> None: ...
    @overload
    def find_style_main_text(self, field: Field, isForwardDirection: bool, /) -> bool: ...
    def find_style_main_text(self, field: Field, isForwardDirection: bool = ..., /) -> None | bool:
        if isForwardDirection is ...:
            # Go backward first. Go forward then.
            if not self.find_style_main_text(field, False):
                self.find_style_main_text(field, True)
            return None

        self.__is_forward_direction = isForwardDirection

        return self.find_paragraph(field.start.parent_paragraph, isForwardDirection, False) is not None

    @staticmethod
    def get_paragraph_inlines(paragraph: Paragraph) -> NodeCollection:
        return paragraph.get_child_nodes(
            [NodeType.Run, NodeType.Footnote, NodeType.FieldStart, NodeType.FieldEnd], False)

    @staticmethod
    def is_empty_section_break_paragraph(paragraph: Paragraph) -> bool:
        return paragraph.is_section_break_paragraph and paragraph.runs.count == 0

    @property
    def is_forward_page_scan(self) -> bool:
        return self.__is_forward_direction

    def is_paragraph_acceptable(self, paragraph: Paragraph) -> bool:
        return (not self.__is_forward_direction) or (not StyleFinder.is_empty_section_break_paragraph(paragraph))

    @staticmethod
    def is_paragraph_break_included(paragraph: Paragraph) -> bool:
        if paragraph.parent_node.node_type != NodeType.Cell:
            return True

        if paragraph.next_non_annotation_sibling is not None:
            return True

        return False

    @staticmethod
    def is_style_name_or_any_alias_same(style: Style, styleName: str) -> bool:
        if stringutil.equals_ordinal_ignore_case(styleName, style.name):
            return True

        for alias in style.get_aliases_internal():
            if stringutil.equals_ordinal_ignore_case(styleName, alias):
                return True

        return False

    def need_cache_page_scan_result(self, paragraph: Paragraph) -> bool:
        return (not self.is_forward_page_scan) or paragraph is None

    def on_all_pages_scanned(self) -> None:
        # 3. MS Word scans contents after the field in forward direction.
        self.__is_forward_direction = True

    def on_page_scanned(self) -> None:
        # 2. MS Word scans every page before the field's one in backward direction.
        self.__is_forward_direction = False

    def require_case_sensitive_comparison(self, styleName: str) -> bool:
        if styleName in self.__case_sensitive_cache:
            return self.__case_sensitive_cache[styleName]

        result = self.require_case_sensitive_comparison_core(styleName)
        self.__case_sensitive_cache[styleName] = result

        return result

    def require_case_sensitive_comparison_core(self, styleName: str) -> bool:
        count = 0
        for style in self.__styles:
            if StyleFinder.is_style_name_or_any_alias_same(style, styleName):
                count += 1

            if count > 1:
                return True

        return False