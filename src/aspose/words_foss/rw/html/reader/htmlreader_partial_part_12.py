from __future__ import annotations
from aspose.words_foss.rw.htmlcommon.htmlutil import BaseTargetDocumentProperty
from aspose.words_foss.model.document.loadformat import LoadFormat
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import uriutil
    from aspose.words_foss.model.document.breaktype import BreakType
    from aspose.words_foss.rw.html.css.cssdisplaytype import CssDisplayType
    from dotnet.exceptions import NotImplementedException
    from aspose.words_foss.rw.html.reader.handlenodeaction import HandleNodeAction
    from aspose.words_foss.rw.html.css.htmlelementdisplaystate import HtmlElementDisplayState
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.rw.html.reader.htmlframesetreader import HtmlFramesetReader
    from aspose.words_foss.rw.html.reader.htmlrubyreader import HtmlRubyReader
    from aspose.words_foss.rw.htmlcommon.htmlutil import validate_uri
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    BreakType = _lazy_import(globals(), 'BreakType', 'aspose.words_foss.model.document.breaktype', 'BreakType')
    CssDisplayType = _lazy_import(globals(), 'CssDisplayType', 'aspose.words_foss.rw.html.css.cssdisplaytype', 'CssDisplayType')
    NotImplementedException = _lazy_import(globals(), 'NotImplementedException', 'dotnet.exceptions', 'NotImplementedException')
    HandleNodeAction = _lazy_import(globals(), 'HandleNodeAction', 'aspose.words_foss.rw.html.reader.handlenodeaction', 'HandleNodeAction')
    HtmlElementDisplayState = _lazy_import(globals(), 'HtmlElementDisplayState', 'aspose.words_foss.rw.html.css.htmlelementdisplaystate', 'HtmlElementDisplayState')
    HtmlFramesetReader = _lazy_import(globals(), 'HtmlFramesetReader', 'aspose.words_foss.rw.html.reader.htmlframesetreader', 'HtmlFramesetReader')
    HtmlRubyReader = _lazy_import(globals(), 'HtmlRubyReader', 'aspose.words_foss.rw.html.reader.htmlrubyreader', 'HtmlRubyReader')
    validate_uri = _lazy_import(globals(), 'validate_uri', 'aspose.words_foss.rw.htmlcommon.htmlutil', 'validate_uri')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class HtmlReader_partial_part_12:
    def handle_display_invariant_element(self, element: HtmlElementNode, isStart: bool, displayType: CssDisplayType) -> HandleNodeAction:
        name = element.name
        if name == "html":
            if isStart:
                self._HtmlReader__vml_shape_reader.handle_html(element)
            return HandleNodeAction.HandledTraverseChildren
        if name == "head":
            return HandleNodeAction.HandledTraverseChildren
        if name == "title":
            if isStart:
                self._HtmlReader__builder.document.built_in_document_properties["Title"].from_string(element.get_inner_text())
            return HandleNodeAction.HandledSkipChildren
        if name == "meta":
            if isStart:
                self.handle_meta(element)
            return HandleNodeAction.HandledSkipChildren
        if name == "base":
            # WORDSNET-21682 Previously, URI from the 'href' attribute of the 'base' tag always overrode
            # the base URI specified in load options. Now we combine those URIs, because URI from 'href'
            # may be relative.
            if isStart:
                href = validate_uri(element.attributes.get_attribute_value("href", ""))
                self._HtmlReader__base_uri = uriutil.construct_unescaped_absolute_uri(self._HtmlReader__base_uri, href)

            # WORDSNET-21522 Attribute "target" of the "base" element should be preserved in a custom document
            # property. This makes it possible to restore that attribute value upon saving to HTML. MS Word saves
            # the default "target" value in that custom property too.
            target = element.attributes.get_attribute_value("target", "")
            if (target
                    and self._HtmlReader__apply_document_wide_formatting
                    and not self._HtmlReader__builder.document.custom_document_properties.contains(BaseTargetDocumentProperty)):
                self._HtmlReader__builder.document.custom_document_properties.add(BaseTargetDocumentProperty, target)

            return HandleNodeAction.HandledSkipChildren
        # Script element should be ignored.
        if name == "script":
            # WORDSNET-19023 Warn the user about the presence of unsupported scripts.
            if not self._HtmlReader__ignored_any_script_nodes:
                self.warn(WarningType.UnexpectedContent,
                          "HTML client-side scripts are not supported. Scripts have been ignored.")
                self._HtmlReader__ignored_any_script_nodes = True
            return HandleNodeAction.HandledSkipChildren
        if name == "noscript":
            # "<noscript>" elements are invisible in browsers when scripting is enabled.
            if self._HtmlReader__settings.IgnoreNoscriptElements:
                return HandleNodeAction.HandledSkipChildren
            return HandleNodeAction.NotHandled
        # Elements that should be ignored.
        # 'style' and 'link' are already processed in the first pass.
        if name in ("style", "link"):
            return HandleNodeAction.HandledSkipChildren
        if name == "body":
            # 'body' element is handled for any value of mStyleResolver.ElementDisplayState, because:
            # 1) Its nested elements can be visible.
            # 2) Text nodes with HtmlElementDisplayState.None (display:none) or HtmlElementDisplayState.Hidden ('visibility:hidden')
            # display states are imported to model as hidden runs.
            self.handle_body(isStart)
            return HandleNodeAction.HandledTraverseChildren

        # Form Elements
        if name == "input":
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledTraverseChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            if isStart:
                self.handle_input(element)
            return HandleNodeAction.HandledTraverseChildren
        if name == "select":
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledTraverseChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            self.handle_select(element, isStart)

            return HandleNodeAction.HandledTraverseChildren
        if name == "option":
            # Using 'table-columns' or 'table-column-group' outside table context leads to element hiding.
            if (not self.is_table_column_or_column_group_element()
                    and self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible):
                self.handle_option(element, isStart)
            return HandleNodeAction.HandledSkipChildren

        # Special elements
        if name == "a":
            # Using 'table-columns' or 'table-column-group' outside table context leads to element hiding.
            if self.is_table_column_or_column_group_element():
                return HandleNodeAction.HandledSkipChildren

            # WORDSNET-21612 We used to ignore hidden anchors here but now we always import them, because MS Word
            # does so. Actually, MS Word always imports other hidden elements, too, but we don't fully mimic its
            # behavior. The reason is that we already have some requests from customers (for example, WORDSNET-8381)
            # asking us to ignore certain hidden elements on import. As a result, this fix has been implemented only
            # for hidden anchors.
            self.handle_anchor(element, isStart)

            return HandleNodeAction.HandledTraverseChildren
        if name == "br":
            if isStart and (self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible):
                self.handle_break(element)
            return HandleNodeAction.HandledTraverseChildren
        if name == "img":
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledTraverseChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            if isStart:
                self.handle_image(element)

            return HandleNodeAction.HandledTraverseChildren
        if name == "svg":
            raise NotImplementedException("FOSS")
        if name == "math":
            if (self.is_table_column_or_column_group_element()
                    or displayType == CssDisplayType.TableRow
                    or displayType == CssDisplayType.TableRowGroup
                    or displayType == CssDisplayType.TableFooterGroup):
                return HandleNodeAction.HandledSkipChildren

            if self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible:
                self.handle_math_ml(element)

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            return HandleNodeAction.HandledSkipChildren
        if name == "embed":
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledTraverseChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            if isStart:
                self.handle_embed(element)

            return HandleNodeAction.HandledTraverseChildren
        if name == "object":
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledTraverseChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            if isStart:
                return self.handle_object(element)
            return HandleNodeAction.HandledTraverseChildren
        if name == "iframe":
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledSkipChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            if isStart:
                self.handle_iframe(element)

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            # WORDSNET-10462 IFRAME contents should be ignored, since it is only visible in legacy browsers
            # that do not support IFRAME elements. We return false here to prevent processing of IFRAME's children.
            return HandleNodeAction.HandledSkipChildren
        if name == "plaintext":
            return HandleNodeAction.HandledTraverseChildren
        if name == "textarea":
            # Using 'table-columns' or 'table-column-group' outside table context leads to element hiding.
            if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
                return HandleNodeAction.HandledSkipChildren

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            self.handle_textarea(isStart)

            self._HtmlReader__paragraph_arranger.set_is_para_start_needed_if_node_is_block_level()

            return HandleNodeAction.HandledTraverseChildren
        if name == "frameset":
            if self._HtmlReader__load_format == LoadFormat.Chm:
                self.warn(WarningType.DataLoss, "HTML frames are not supported when loading a CHM document.")
            else:
                # We delegate frameset reading to HtmlFramesetReader class and skip this element in HtmlReader.
                frameset_reader = HtmlFramesetReader(self._HtmlReader__builder.document,
                                                     self._HtmlReader__base_uri,
                                                     self._HtmlReader__resource_loader)
                frameset_reader.read(element)
            return HandleNodeAction.HandledSkipChildren
        # Table elements
        if name == "table":
            if self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible:
                self.handle_table(element)
            return HandleNodeAction.HandledSkipChildren
        if name in ("thead", "tbody", "tfoot", "colgroup", "col"):
            # These nodes are processed in HtmlTable.
            return HandleNodeAction.HandledSkipChildren
        if name in ("th", "td", "caption"):
            if self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible:
                self.handle_cell(isStart)
            return HandleNodeAction.HandledTraverseChildren
        if name in ("ul", "ol"):
            # Using 'table-columns' or 'table-column-group' outside table context leads to element hiding.
            if self.is_table_column_or_column_group_element():
                return HandleNodeAction.HandledSkipChildren

            # WORDSNET-22044 We used to ignore hidden lists here but now we always import them, because MS Word
            # does so.
            # Also lists with any display type will be handled.
            self.handle_list(isStart)
            if not isStart:
                # If the list is empty then we should insert a bookmark after the current paragraph.
                # The bookmark will be inserted later when all hyperlinks will be collected.
                if not self._HtmlReader__builder.current_paragraph.is_list_item:
                    self._HtmlReader__html_hyperlink_resolver.add_pending_bookmark_if_needed(element)
                else:
                    # The start of bookmark was created during handling the first list item.
                    self._HtmlReader__html_hyperlink_resolver.add_pending_end_bookmark_if_needed(element)
            return HandleNodeAction.HandledTraverseChildren
        if name == "ruby":
            # In AW document model, ruby nodes cannot nest inside other ruby nodes. That's why we have to flattern
            # ruby elements and end the current ruby node before starting another one.
            if self._HtmlReader__ruby_reader is not None:
                self._HtmlReader__ruby_reader.flush()
                self._HtmlReader__ruby_reader = None

            if isStart:
                self._HtmlReader__ruby_reader = HtmlRubyReader(self._HtmlReader__builder,
                                                               self._HtmlReader__style_resolver.element_declarations,
                                                               self._HtmlReader__text_is_in_visual_order)

            return HandleNodeAction.HandledTraverseChildren
        if name == "rp":
            # <rp> elements inside <ruby> are not visible in browsers that support <ruby> elements.
            # However, <rp> outside <ruby> are treated as normal inline elements.
            if self._HtmlReader__ruby_reader is None:
                return HandleNodeAction.HandledTraverseChildren
            return HandleNodeAction.HandledSkipChildren
        if name == "rt":
            if self._HtmlReader__ruby_reader is not None:
                if self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.None_:
                    # Like MS Word, we simply ignore <rt> elements with 'display:none'. If the current <ruby> element
                    # contains no other <rt> elements that are visible, the <ruby> element will be treated as a usual
                    # <span> without a ruby annotation.
                    return HandleNodeAction.HandledSkipChildren
                self._HtmlReader__ruby_reader.is_writing_top_text = isStart
            return HandleNodeAction.HandledTraverseChildren
        if name in ("dl", "dt", "dd"):
            # Using 'table-columns' or 'table-column-group' outside table context leads to element hiding.
            if self.is_table_column_or_column_group_element():
                return HandleNodeAction.HandledSkipChildren

            if self._HtmlReader__style_resolver.is_block_level_element():
                self.handle_description_list(isStart)
            return HandleNodeAction.HandledTraverseChildren
        if name == "ins":
            # Regardless of how the tag is processed(inline, block, etc) it is necessary to make preparations.
            if isStart and (self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible):
                self.handle_revision(self._HtmlReader__style_resolver.element_insertion_revision)
            return HandleNodeAction.NotHandled
        if name == "del":
            # Regardless of how the tag is processed(inline, block, etc) it is necessary to make preparations.
            if isStart and (self._HtmlReader__style_resolver.element_display_state == HtmlElementDisplayState.Visible):
                self.handle_revision(self._HtmlReader__style_resolver.element_deletion_revision)
            return HandleNodeAction.NotHandled
        if name == "mbp:pagebreak":
            # mbp:pagebreak, mbp:nu & mbp:section are custom tags used in MOBI and AZW3 documents.
            if isStart:
                self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

                # The new break is inserted into a separate run and we need to apply its formatting appropriately.
                self.apply_font_formatting(True)

                self._HtmlReader__builder.insert_break_core(BreakType.PageBreak, False)

            return HandleNodeAction.HandledTraverseChildren

        return HandleNodeAction.NotHandled

    def handle_display_table_element(self, node: HtmlElementNode, isStart: bool) -> HandleNodeAction:
        if not self.is_table_element():
            return HandleNodeAction.NotHandled

        if self._HtmlReader__style_resolver.element_display_state != HtmlElementDisplayState.Visible:
            return HandleNodeAction.HandledSkipChildren

        if self.handle_table(node):
            return HandleNodeAction.HandledSkipChildren

        # If the table after import does not have rows and columns,
        # we import it as a block-level or inline element depending on "display" property.
        if self._HtmlReader__style_resolver.element_display_type == CssDisplayType.Table:
            self.handle_paragraph(isStart)
        elif self._HtmlReader__style_resolver.element_display_type == CssDisplayType.InlineTable:
            self.handle_span(node, isStart)

        return HandleNodeAction.HandledTraverseChildren

    def is_table_element(self) -> bool:
        display_type = self._HtmlReader__style_resolver.element_display_type
        if display_type == CssDisplayType.Table or display_type == CssDisplayType.InlineTable:
            return True
        return False