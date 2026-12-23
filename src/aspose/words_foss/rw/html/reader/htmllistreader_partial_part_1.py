from __future__ import annotations
from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html.css.boxmodel.csslength import CssLength
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.css.htmlelementpart import HtmlElementPart
    from aspose.words_foss.rw.html.htmllist.htmllistitemmarker import HtmlListItemMarker
    from aspose.words_foss.rw.html.reader.htmllistlevelinfo import HtmlListLevelInfo
    from aspose.words_foss.rw.html.reader.htmlpseudoelementlistiteminfo import HtmlPseudoElementListItemInfo
    from aspose.words_foss.rw.html.reader.htmlreallistiteminfo import HtmlRealListItemInfo
    from aspose.words_foss.rw.html.parser.nodes.htmltextnode import HtmlTextNode
    from aspose.words_foss.model.lists.listlevel import ListLevel
    from aspose.words_foss.model.lists.listlevelalignment import ListLevelAlignment
    from aspose.words_foss.model.lists.listtemplate import ListTemplate
    from aspose.words_foss.model.lists.listtrailingcharacter import ListTrailingCharacter
    from aspose.words_foss.model.text.tabalignment import TabAlignment
    from aspose.words_foss.model.text.tableader import TabLeader
else:
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CssLength = _lazy_import(globals(), 'CssLength', 'aspose.words_foss.rw.html.css.boxmodel.csslength', 'CssLength')
    HtmlElementNode = _lazy_import(globals(), 'HtmlElementNode', 'aspose.words_foss.rw.html.parser.nodes.htmlelementnode', 'HtmlElementNode')
    HtmlElementPart = _lazy_import(globals(), 'HtmlElementPart', 'aspose.words_foss.rw.html.css.htmlelementpart', 'HtmlElementPart')
    HtmlListItemMarker = _lazy_import(globals(), 'HtmlListItemMarker', 'aspose.words_foss.rw.html.htmllist.htmllistitemmarker', 'HtmlListItemMarker')
    HtmlListLevelInfo = _lazy_import(globals(), 'HtmlListLevelInfo', 'aspose.words_foss.rw.html.reader.htmllistlevelinfo', 'HtmlListLevelInfo')
    HtmlPseudoElementListItemInfo = _lazy_import(globals(), 'HtmlPseudoElementListItemInfo', 'aspose.words_foss.rw.html.reader.htmlpseudoelementlistiteminfo', 'HtmlPseudoElementListItemInfo')
    HtmlRealListItemInfo = _lazy_import(globals(), 'HtmlRealListItemInfo', 'aspose.words_foss.rw.html.reader.htmlreallistiteminfo', 'HtmlRealListItemInfo')
    HtmlTextNode = _lazy_import(globals(), 'HtmlTextNode', 'aspose.words_foss.rw.html.parser.nodes.htmltextnode', 'HtmlTextNode')
    ListLevel = _lazy_import(globals(), 'ListLevel', 'aspose.words_foss.model.lists.listlevel', 'ListLevel')
    ListLevelAlignment = _lazy_import(globals(), 'ListLevelAlignment', 'aspose.words_foss.model.lists.listlevelalignment', 'ListLevelAlignment')
    ListTrailingCharacter = _lazy_import(globals(), 'ListTrailingCharacter', 'aspose.words_foss.model.lists.listtrailingcharacter', 'ListTrailingCharacter')
    TabAlignment = _lazy_import(globals(), 'TabAlignment', 'aspose.words_foss.model.text.tabalignment', 'TabAlignment')
    TabLeader = _lazy_import(globals(), 'TabLeader', 'aspose.words_foss.model.text.tableader', 'TabLeader')


class HtmlListReader_partial_part_1:
    def apply_list_label_formatting(self) -> None:
        document_formatter = self._HtmlListReader__document_formatter
        builder = self._HtmlListReader__builder

        pushed_elements_count = 0

        first_child_element = document_formatter.current_element
        while (first_child_element.get_first_child_element() is not None) and (
            first_child_element.get_first_child_element().element_name == "span"
        ):
            first_child_element = first_child_element.get_first_child_element()

            document_formatter.push_element(first_child_element, False)

            pushed_elements_count += 1

        # WORDSNET-26508 Apply formatting of list label to paragraph break font instead of list label font.
        document_formatter.to_font(
            builder.current_paragraph.paragraph_break_font,
            builder.current_paragraph.paragraph_style,
        )

        for _ in range(pushed_elements_count):
            document_formatter.pop_element()

        current_element = document_formatter.current_element

        # We should re-push current element. See Text18318Margins.
        document_formatter.pop_element()
        document_formatter.push_element(current_element, False)

    def begin_item(self, node: HtmlElementNode) -> None:

        # WORDSNET-23569, WORDSNET-10611 Start a new list for an orphan list item.
        if len(self._HtmlListReader__list_level_infos) == 0:
            self.begin_level("ul", True)

        self.handle_list_item_element(node)
        self._HtmlListReader__opened_list_item_count += 1

    @overload
    def begin_level(self, tag: str, /) -> None: ...
    @overload
    def begin_level(self, tag: str, isImplicit: bool, /) -> None: ...
    def begin_level(self, tag: str, isImplicit: bool = ..., /) -> None:
        if isImplicit is ...:
            isImplicit = False

        # A new level ends the current list item.
        self._HtmlListReader__item = None

        level_number = self.current_level_number + 1
        new_list_level_info = HtmlListLevelInfo(level_number, isImplicit)

        new_list_level_info.list_template = self.get_list_template(tag, level_number)
        new_list_level_info.default_list_item_marker = HtmlListItemMarker.get_from_list_tag(tag, level_number)

        new_list_level_info.is_none_list_style = (
            self._HtmlListReader__document_formatter.element_declarations.contains_identifier(
                "list-style-type", "none"
            )
        )

        start_value = 1
        start_attribute = self._HtmlListReader__document_formatter.current_element.get_attribute_value("start")
        if start_attribute is not None:
            parsed_start_value = formatterpal.try_parse_int(start_attribute)
            if parsed_start_value >= 0:
                start_value = parsed_start_value
        new_list_level_info.start_value = start_value

        # A left indent value from the document builder is applied at the top-level of a list so all its sublevels
        # get indented as well.
        if len(self._HtmlListReader__list_level_infos) == 0:
            self.calculate_whole_list_left_indent()

        self._HtmlListReader__list_level_infos.append(new_list_level_info)

    @property
    def current_list_has_list_items(self) -> bool:
        list_level_info = self.current_list_level_info
        if list_level_info is None:
            return False

        return list_level_info.list_item_count > 0

    @property
    def current_list_level(self) -> ListLevel:
        list_level_info = self.current_list_level_info
        return list_level_info.current_list_level if list_level_info is not None else None

    def end_item(self) -> None:

        # Note that the item may already be closed here. For example, if it belongs to a nested level.
        self._HtmlListReader__item = None
        self._HtmlListReader__opened_list_item_count -= 1

        # WORDSNET-14529 List items can be nested if they are set via nested elements
        # (for example, &lt;span&gt;) with 'display: list-item' style.
        # So we should close implicit lists only after last opened list item is closed.
        if (self._HtmlListReader__opened_list_item_count == 0) and self.current_list_level_info.is_implicit:
            self.end_level()

    def get_list_item_marker(self) -> HtmlListItemMarker:
        list_style_type = self._HtmlListReader__document_formatter.element_declarations.get_identifier(
            "list-style-type"
        )
        return HtmlListItemMarker.get_from_list_style_type(list_style_type)

    def get_list_template(self, listTag: str, listLevel: int) -> ListTemplate:
        list_item_marker = self.get_list_item_marker()
        if list_item_marker is None:
            list_item_marker = HtmlListItemMarker.get_from_list_tag(listTag, listLevel)
        return list_item_marker.list_template

    @staticmethod
    def get_text_of_first_text_node(node: HtmlElementNode) -> str:
        from aspose.words_foss.rw.html.reader.htmllistreader import HtmlListReader

        for child_node in node.children:
            # WORDSNET-21142 Check if it's a text node that doesn't contain only new line and space characters.
            # We ignore such whitespace text nodes, because they are there only to indent elements of HTML code and
            # contain no meaningful text.
            text_node = child_node if isinstance(child_node, HtmlTextNode) else None
            if (text_node is not None) and htmlutil.contains_anything_but_whitespaces(text_node.text, True):
                return text_node.text

            html_element_node = child_node if isinstance(child_node, HtmlElementNode) else None
            if html_element_node is not None:
                text = HtmlListReader.get_text_of_first_text_node(html_element_node)
                if text != "":
                    return text

        return ""

    def handle_list_item_element(self, node: HtmlElementNode) -> None:
        from aspose.words_foss.rw.html.reader.htmllistreader import HtmlListReader

        document_formatter = self._HtmlListReader__document_formatter
        builder = self._HtmlListReader__builder

        list_level_info = self.current_list_level_info

        list_item_marker = self.get_list_item_marker()
        if list_item_marker is None:
            list_item_marker = list_level_info.default_list_item_marker

        image_url = document_formatter.element_declarations.get_uri("list-style-image")
        is_list_item_none_list_style = document_formatter.element_declarations.contains_identifier(
            "list-style-type", "none"
        )

        list_item_value_attribute = document_formatter.current_element.get_attribute_value("value", "-1")
        list_item_value = formatterpal.try_parse_int(list_item_value_attribute)
        # WORDSNET-20283 Ignore "start at" values that are not accepted by MS Word. This is what MS Word does when
        # it loads HTML.
        if ListLevel.is_start_at_valid(list_item_value):
            list_level_info.start_value = list_item_value
            list_level_info.list_item_count = 0

        is_paragraph_list_item = htmlutil.is_paragraph_or_heading_element(
            document_formatter.current_element.element_name
        )
        self._HtmlListReader__is_last_list_item_paragraph_list_item = is_paragraph_list_item

        document_formatter.switch_to_part(HtmlElementPart.Before, False)
        generated_content = document_formatter.get_generated_content()
        document_formatter.switch_to_part(HtmlElementPart.Element, False)

        # WORDSNET-11999 Import list item with 'list-style-type:none' style as simple paragraph.
        # WORDSNET-17520 Import list item with empty generated content as simple paragraph.
        is_import_list_item_as_paragraph = (
            is_list_item_none_list_style
            and (not is_paragraph_list_item)
            and (not stringutil.has_chars(image_url))
            and (not stringutil.has_chars(generated_content))
        )

        is_pseudo_element_list_item = False

        html_list_item = None
        if not is_import_list_item_as_paragraph:
            html_list_item = self.get_html_list_item(
                list_level_info,
                list_item_marker,
                image_url,
                generated_content,
                is_list_item_none_list_style,
                is_paragraph_list_item,
            )
            html_model_list = self._HtmlListReader__model_list_manager.add_list_item(
                list_level_info.list_template, html_list_item
            )

            is_pseudo_element_list_item = html_list_item.is_pseudo_element

            list_level_number = html_list_item.list_level_id.list_level_number

            builder.list_format.list = html_model_list.list
            builder.list_format.list_level_number = list_level_number

            list_level = html_model_list.get_list_level(list_level_number).list_level
            list_level_info.current_list_level = list_level

            # Implicit lists that contain orphan list items (<li> elements that have no parent <ol>/<ul> elements) have
            # zero default indentation.
            if list_level_info.is_implicit:
                list_level.text_position = 0
                list_level.number_position = 0

            if is_paragraph_list_item:
                self.apply_list_label_formatting()

        list_level_info.list_item_marker = list_item_marker
        list_level_info.list_item_count += 1

        if (not is_import_list_item_as_paragraph) and self._HtmlListReader__adjust_marker_positions:
            # WORDSNET-12958 List numbers are not aligned in output Html/Doc/Docx.
            list_level_info.current_list_level.alignment = ListLevelAlignment.Left

        marker_text_width = (
            self.get_marker_text_width(html_list_item, image_url)
            if not is_import_list_item_as_paragraph
            else 0
        )

        # WORDSNET-12668 List padding simulation spans writed by HTML Export aren't recognized during importing.
        # We write the padding simulation in HtmlListWriter.WritePaddingSimulation() method.
        padding_simulation_width = document_formatter.element_declarations.get_length(
            htmlconstants.ListPaddingSimulation
        )
        if mathutil.is_min_value(padding_simulation_width):
            padding_simulation_width = 0

        if (not is_paragraph_list_item) and is_pseudo_element_list_item:
            text = HtmlListReader.get_text_of_first_text_node(node)
            text = htmlutil.remove_control_chars_and_whitespaces(text, False)
            if text.startswith(" "):
                padding_simulation_width += htmlconstants.FirstSpaceWidth

        display_str = document_formatter.element_declarations.get_identifier("display")
        is_display_list_item = (display_str == "") or stringutil.equals_ignore_case(display_str, "list-item")

        text_indent = document_formatter.element_declarations.get_css_length("text-indent")

        # Markers are inside if 'li' elements aren't located inside 'ul' or 'ol' elements. Chrome browser uses
        # this behavior and we do the same. Also markers are inside if no native list marker is shown.
        # For bulleted items imported from pseudo-elements marker is located inside if text-indent is greater than
        # or equals 0.
        is_inside_list_style_position = (not is_pseudo_element_list_item) and (
            document_formatter.element_declarations.contains_identifier("list-style-position", "inside")
        )

        is_marker_position_inside = (
            is_paragraph_list_item
            or is_import_list_item_as_paragraph
            or list_level_info.is_implicit
            or (list_level_info.is_none_list_style and (not is_pseudo_element_list_item))
            or (not is_display_list_item)
            or is_inside_list_style_position
            or (
                is_pseudo_element_list_item
                and ((text_indent.value >= 0) or (abs(text_indent.value) <= marker_text_width))
            )
        )

        if (not is_import_list_item_as_paragraph) and is_marker_position_inside:
            list_level_info.current_list_level.alignment = ListLevelAlignment.Left
            if (
                (not is_pseudo_element_list_item)
                and (not is_paragraph_list_item)
                and (list_level_info.is_none_list_style or (not is_display_list_item))
            ):
                list_level_info.current_list_level.trailing_character = ListTrailingCharacter.Nothing

        marker_to_text_distance = 0
        if self._HtmlListReader__adjust_marker_positions or is_marker_position_inside:
            marker_to_text_distance = marker_text_width + padding_simulation_width

            if (not is_paragraph_list_item) and (not is_pseudo_element_list_item):
                marker_to_text_distance += htmlconstants.ListLabelToTextWidth
        elif not is_import_list_item_as_paragraph:
            marker_to_text_distance = (
                list_level_info.current_list_level.text_position
                - list_level_info.current_list_level.number_position
            )

        if is_pseudo_element_list_item and (not is_paragraph_list_item):
            # Depending on the direction we should import marker info not only from ::before but also
            # ::after pseudo-element, but markers do not work properly in browser for it.
            # For ::after pseudo-element we also must read 'padding-left' and we may implement it in the future.
            bullet_padding_from_pseudo_element = (
                document_formatter.before_pseudo_element_declarations.get_css_length("padding-right")
            )

            # WORDSNET-24702 List items with markers specified by ::before or ::after pseudo-elements
            # and without padding shouldn't have trailing character.
            if (bullet_padding_from_pseudo_element.value == 0) and (padding_simulation_width == 0):
                list_level_info.current_list_level.trailing_character = ListTrailingCharacter.Nothing

            marker_to_text_distance = marker_text_width + padding_simulation_width

            self._HtmlListReader__item = HtmlPseudoElementListItemInfo(
                builder.current_paragraph,
                CssLength(self._HtmlListReader__whole_list_left_indent, True),
                self.get_current_element_left_indent(),
                bullet_padding_from_pseudo_element,
                CssLength(marker_to_text_distance, True),
                is_marker_position_inside,
                is_list_item_none_list_style,
            )
        else:
            padding_property = "padding-right" if document_formatter.is_block_rtl() else "padding-left"
            padding = document_formatter.element_declarations.get_css_length(padding_property)

            self._HtmlListReader__item = HtmlRealListItemInfo(
                builder.current_paragraph,
                CssLength(self._HtmlListReader__whole_list_left_indent, True),
                self.get_current_element_left_indent(),
                padding,
                CssLength(marker_to_text_distance, True),
                is_marker_position_inside,
                is_list_item_none_list_style,
            )

    def indent_current_paragraph_as_list_item_if_needed(self) -> None:
        item = self._HtmlListReader__item
        if (item is None) or (self._HtmlListReader__builder.current_paragraph is not item.paragraph):
            # The current paragraph is not a list item.
            return

        current_list_level_info = self.current_list_level_info
        list_level = current_list_level_info.current_list_level

        left_indent = self.get_current_element_left_indent()
        text_indent = self._HtmlListReader__document_formatter.element_declarations.get_css_length("text-indent")

        first_line_indent = item.get_first_line_indent(left_indent, text_indent)

        if (
            self._HtmlListReader__adjust_marker_positions
            or left_indent.is_custom
            or first_line_indent.is_custom
            or (not mathutil.is_zero(self._HtmlListReader__whole_list_left_indent))
        ):
            self._HtmlListReader__builder.paragraph_format.left_indent = item.get_left_indent(
                left_indent, text_indent
            ).value
            self._HtmlListReader__builder.paragraph_format.first_line_indent = first_line_indent.value

            tab_stop = item.get_tab_stop(left_indent, text_indent, list_level)
            self._HtmlListReader__builder.paragraph_format.tab_stops.clear()
            if tab_stop is not None:
                tab_alignment = (
                    TabAlignment.Right
                    if self._HtmlListReader__document_formatter.is_block_rtl()
                    else TabAlignment.Left
                )
                self._HtmlListReader__builder.paragraph_format.tab_stops.add(
                    tab_stop.value, tab_alignment, TabLeader.None_
                )

            if list_level is not None:
                list_level.para_pr.tab_stops.clear()

    @property
    def is_at_start_of_list_item(self) -> bool:
        item = self._HtmlListReader__item
        return bool(
            (item is not None)
            and (self._HtmlListReader__builder.current_paragraph is item.paragraph)
            and self._HtmlListReader__builder.is_at_start_of_paragraph
        )

    @property
    def is_list_item_none_list_style(self) -> bool:
        item = self._HtmlListReader__item
        return (item is not None) and item.is_list_item_none_list_style