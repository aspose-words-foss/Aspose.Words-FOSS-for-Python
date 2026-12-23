from __future__ import annotations

import datetime
from typing import TYPE_CHECKING



from aspose.words_foss.model.fields.nodes.fieldseparator import FieldSeparator
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.foundation.base import uriutil
    from aspose.foundation.collections import stackextension
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.htmlcommon import htmlutil
    from aspose.words_foss.model.fields.fieldtype import FieldType
    from aspose.words_foss.model.footnotes.footnotetype import FootnoteType
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    uriutil = _lazy_import(globals(), 'uriutil', 'aspose.foundation.base', 'uriutil')
    stackextension = _lazy_import(globals(), 'stackextension', 'aspose.foundation.collections', 'stackextension')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    htmlutil = _lazy_import(globals(), 'htmlutil', 'aspose.words_foss.rw.htmlcommon', 'htmlutil')
    FieldType = _lazy_import(globals(), 'FieldType', 'aspose.words_foss.model.fields.fieldtype', 'FieldType')
    FootnoteType = _lazy_import(globals(), 'FootnoteType', 'aspose.words_foss.model.footnotes.footnotetype', 'FootnoteType')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')

if TYPE_CHECKING:
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.words_foss.model.revisions.editrevision import EditRevision
    from aspose.words_foss.model.footnotes.footnote import Footnote
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode


class HtmlReader_partial_part_6:
    def handle_anchor(self, node: HtmlElementNode, isStart: bool) -> None:

        # WORDSNET-27579 Inline-level <a> elements may map to the "Hyperlink" style so their style needs to be processed
        # and remembered for later use by child elements.
        if self.is_inline_element():
            if isStart:
                self._HtmlReader__style_resolver.handle_span_start()
            else:
                self._HtmlReader__style_resolver.handle_span_end()

        # It could be a bookmark or a hyperlink.
        href = htmlutil.validate_uri(node.attributes.get_attribute_value("href", ""))
        if isStart:
            self._HtmlReader__html_hyperlink_resolver.add_hyperlink(href)

        if href != "" and not uriutil.is_sub_address_only(href):
            href = uriutil.construct_absolute_uri(self._HtmlReader__base_uri, href)
        bookmarkName = node.attributes.get_attribute_value("name", "")

        # If no "name" specified try "id". "name" is marked as obsolete but used by MS Word.
        if not stringutil.has_chars(bookmarkName):
            bookmarkName = node.attributes.get_attribute_value("id", "")

        if stringutil.has_chars(bookmarkName) and self._HtmlReader__settings.HyperlinkProcessor is not None:
            bookmarkName = self._HtmlReader__settings.HyperlinkProcessor.map_bookmark_name(bookmarkName)

        if self.handle_comment_anchor(bookmarkName, href, isStart):
            return

        if self.handle_footnote_anchor(
                FootnoteType.Footnote,
                self._HtmlReader__footnotes,
                htmlconstants.FootnoteReferenceIdPrefix,
                htmlconstants.FootnoteHyperlinkHrefPrefix,
                htmlconstants.FootnoteReferenceHyperlinkHrefPrefix,
                bookmarkName,
                href,
                isStart):
            return

        if self.handle_footnote_anchor(
                FootnoteType.Endnote,
                self._HtmlReader__endnotes,
                htmlconstants.EndnoteReferenceIdPrefix,
                htmlconstants.EndnoteHyperlinkHrefPrefix,
                htmlconstants.EndnoteReferenceHyperlinkHrefPrefix,
                bookmarkName,
                href,
                isStart):
            return

        if self.is_element_ignored_on_roundtrip():
            return

        parentNodeIsParagraph = node.parent.name == "p"
        if isStart:
            if self._HtmlReader__style_resolver.is_block_level_element():
                self._HtmlReader__paragraph_arranger.start_para()
                self.apply_paragraph_formatting()
                self._HtmlReader__html_block_reader.update_current_paragraph(False)

            if stringutil.has_chars(href):
                if self.is_valid_hyperlink_href(href):
                    if self._HtmlReader__settings.HyperlinkProcessor is not None:
                        href = self._HtmlReader__settings.HyperlinkProcessor.map_hyperlink_href(href)

                    target = node.attributes.get_attribute_value("target", "")
                    screenTip = node.attributes.get_attribute_value("title", "")
                    # The screen tip's length limit has been chosen arbitrarily. MS Word shows about 2048 characters
                    # of screen tip text at most, Chrome shows 1024 characters, IE even less. Firefox and Opera do not limit
                    # the screen tip's length.
                    maxScreenTipLength = 2048
                    units = screenTip.encode("utf-16-le", "surrogatepass")
                    if len(units) // 2 > maxScreenTipLength:
                        screenTip = units[:2 * (maxScreenTipLength - 1)].decode("utf-16-le", "surrogatepass") + "\u2026"

                    self._HtmlReader__builder.start_hyperlink(href, target, screenTip)
                else:
                    self.warn(WarningType.DataLoss,
                              "The hyperlink '" + href + "' is not supported and it has been ignored.")

            self._HtmlReader__html_hyperlink_resolver.start_anchor_bookmark_if_needed(
                bookmarkName, parentNodeIsParagraph, False)
        else:
            if self._HtmlReader__style_resolver.is_block_level_element():
                self._HtmlReader__paragraph_arranger.end_para()

            # End the hyperlink field in the model if it has been created for this anchor.
            if stringutil.has_chars(href) and self.is_valid_hyperlink_href(href):
                self._HtmlReader__builder.end_hyperlink()

            self._HtmlReader__html_hyperlink_resolver.end_anchor_bookmark_if_needed(
                bookmarkName, parentNodeIsParagraph, False)

    def handle_bookmark_span(self, node: HtmlElementNode) -> bool:
        parentNodeIsParagraph = (node.parent is not None) and (node.parent.name == "p")

        bookmarkName = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.BookmarkStart)
        if bookmarkName != "":
            self._HtmlReader__html_hyperlink_resolver.start_anchor_bookmark_if_needed(
                bookmarkName, parentNodeIsParagraph, True)
            return True

        bookmarkName = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.BookmarkEnd)
        if bookmarkName != "":
            self._HtmlReader__html_hyperlink_resolver.end_anchor_bookmark_if_needed(
                bookmarkName, parentNodeIsParagraph, True)
            return True

        return False

    def handle_comment_anchor(self, bookmarkName: str, href: str, isStart: bool) -> bool:
        if (href.startswith(htmlconstants.CommentHyperlinkHrefPrefix) or
                href.startswith(htmlconstants.CommentReferenceHyperlinkHrefPrefix)):
            self._HtmlReader__is_ignore_hyperlink_content = isStart
            return True

        if bookmarkName.startswith(htmlconstants.CommentReferenceIdPrefix):
            commentId = formatterpal.try_parse_int(
                bookmarkName[len(htmlconstants.CommentReferenceIdPrefix):])
            if commentId == -2147483648:
                if isStart:
                    self.warn(WarningType.DataLoss,
                              str.format(
                                  (
    "Can't parse comment id from '{0}' in anchor element. Positive integer is expected after prefix"
    " '{1}'. Comment possibly has been lost."
),
                                  bookmarkName, htmlconstants.CommentReferenceIdPrefix))
                return True

            if isStart:
                if not self._HtmlReader__comments.contains_key(commentId):
                    self.start_comment(commentId)
            else:
                if commentId not in self._HtmlReader__fully_processed_comments:
                    self.end_comment(commentId)

            return True

        return False

    def handle_field_span(self) -> bool:
        from aspose.words_foss.model.fields.nodes.fieldbundle import FieldBundle
        from aspose.words_foss.model.fields.nodes.fieldstart import FieldStart

        # We don't decide here, which fields are correct and which aren't, we load fields as is.
        # Fields' validation is done during document's post loading actions.

        fieldStartValue = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.FieldStart)
        if fieldStartValue == htmlconstants.FieldStartTrue:
            self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

            fieldStart = self._HtmlReader__builder.insert_field_start(FieldType.FieldPage)
            self._HtmlReader__field_nodes_stack.append(fieldStart)

            return True

        fieldCodeValue = self._HtmlReader__style_resolver.element_declarations.get_string(
            htmlconstants.FieldCode)
        if stringutil.has_chars(fieldCodeValue):
            # WORDSNET-12277 If the text buffer contains some text, it is time to write it to the resulting document.
            # Otherwise, text that comes before the field in the source HTML document will be written after the field
            # in the resulting document.
            self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

            self._HtmlReader__builder.insert_field_code(fieldCodeValue)

            return True

        fieldSeparatorValue = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.FieldSeparator)
        if fieldSeparatorValue == htmlconstants.FieldSeparatorTrue:
            self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

            fieldSeparator = self._HtmlReader__builder.insert_field_separator(FieldType.FieldNone)
            self._HtmlReader__field_nodes_stack.append(fieldSeparator)

            return True

        fieldEndValue = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.FieldEnd)
        if fieldEndValue == htmlconstants.FieldEndTrue:
            self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

            field = FieldBundle()

            field.separator = stackextension.pop_if_instance_of(
                self._HtmlReader__field_nodes_stack, FieldSeparator)
            field.start = stackextension.pop_if_instance_of(
                self._HtmlReader__field_nodes_stack, FieldStart)
            field.end = self._HtmlReader__builder.insert_field_end(
                FieldType.FieldNone, field.separator is not None)

            # WORDSNET-15311 MS Word hides field result for fields with FieldType.None, when displaying DOC documents,
            # so must we set actual FieldType for the field.
            if (field.start is not None) and ((field.separator is not None) or (field.end is not None)):
                field.determine_field_type()

            return True

        return False

    def handle_footnote_anchor(self, footnoteType: FootnoteType, footnotes: IntToObjDictionary[Footnote],
                               footnoteReferenceIdPrefix: str, footnoteHyperlinkHrefPrefix: str,
                               footnoteReferenceHyperlinkHrefPrefix: str, bookmarkName: str, href: str,
                               isStart: bool) -> bool:
        # WORDSNET-10535 Some footnote should be currently in processing in order to deal with footnote's reference text.
        if (href.startswith(footnoteReferenceHyperlinkHrefPrefix) and
                self._HtmlReader__current_footnote is not None):
            footnoteId = formatterpal.try_parse_int(href[len(footnoteReferenceHyperlinkHrefPrefix):])
            if footnoteId == -2147483648 or footnotes[footnoteId] is None:
                return False

            self._HtmlReader__is_footnote_reference_text = isStart
            return True

        if href.startswith(footnoteHyperlinkHrefPrefix):
            footnoteId = formatterpal.try_parse_int(href[len(footnoteHyperlinkHrefPrefix):])
            if footnoteId == -2147483648 or footnotes[footnoteId] is None:
                return False

            self._HtmlReader__is_ignore_hyperlink_content = isStart
            return True

        if bookmarkName.startswith(footnoteReferenceIdPrefix):
            footnoteId = formatterpal.try_parse_int(bookmarkName[len(footnoteReferenceIdPrefix):])
            if footnoteId == -2147483648:
                if isStart:
                    self.warn(WarningType.DataLoss,
                              "Can't parse footnote id from '" + bookmarkName +
                              "'. Positive integer is expected after prefix '" + footnoteReferenceIdPrefix +
                              "'. Footnote has been lost.")

                return True

            # WORDSNET-11705 We ignore duplicate footnotes.
            if footnotes.contains_key(footnoteId):
                self.warn(WarningType.DataLoss,
                          "Document already contains footnote with footnote id '" + str(footnoteId) +
                          "'. Footnote has been lost.")
                return False

            if not isStart:
                # WORDSNET-21724 Previously, HTML reader inserted a footnote at the end of current paragraph.
                # Currently, it inserts the footnote before the document builder's cursor.
                footnote = self._HtmlReader__builder.insert_footnote(footnoteType, None, "")
                footnote.first_paragraph.remove_all_children()
                footnotes.add(footnoteId, footnote)

            return True

        return False

    def handle_revision(self, revision: EditRevision) -> None:

        author = self._HtmlReader__style_resolver.element_declarations.get_string(
            htmlconstants.RevisionAuthor)
        if author != "":
            revision.author = author
        dateTimeStr = self._HtmlReader__style_resolver.element_declarations.get_string(
            htmlconstants.RevisionDateTime)
        dateTime = formatterpal.xml_to_date_time(dateTimeStr)
        if dateTime != datetime.datetime.min:
            revision.date_time = dateTime

    def is_valid_hyperlink_href(self, href: str) -> bool:
        return (self._HtmlReader__settings.HyperlinkProcessor is None) or \
            self._HtmlReader__settings.HyperlinkProcessor.is_valid_hyperlink_href(href)