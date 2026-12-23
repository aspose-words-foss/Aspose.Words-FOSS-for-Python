from __future__ import annotations
import datetime
import math

from aspose.words_foss.model.sections.body import Body
from aspose.words_foss.model.text.comment import Comment
from aspose.words_foss.model.footnotes.footnote import Footnote
from aspose.words_foss.model.text.paragraph import Paragraph
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import mathutil
    from aspose.foundation.base import stringutil
    from aspose.foundation.collections.auto.inttoobjdictionary import IntToObjDictionary
    from aspose.foundation.common import formatterpal
    from aspose.words_foss.model.text.commentrangeend import CommentRangeEnd
    from aspose.words_foss.model.text.commentrangestart import CommentRangeStart
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.rw.html import htmlconstants
    from aspose.words_foss.rw.html.parser.nodes.htmlelementnode import HtmlElementNode
    from aspose.words_foss.model.document.warningtype import WarningType
else:
    mathutil = _lazy_import(globals(), 'mathutil', 'aspose.foundation.base', 'mathutil')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    formatterpal = _lazy_import(globals(), 'formatterpal', 'aspose.foundation.common', 'formatterpal')
    CommentRangeEnd = _lazy_import(globals(), 'CommentRangeEnd', 'aspose.words_foss.model.text.commentrangeend', 'CommentRangeEnd')
    CommentRangeStart = _lazy_import(globals(), 'CommentRangeStart', 'aspose.words_foss.model.text.commentrangestart', 'CommentRangeStart')
    HeaderFooter = _lazy_import(globals(), 'HeaderFooter', 'aspose.words_foss.model.sections.headerfooter', 'HeaderFooter')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    htmlconstants = _lazy_import(globals(), 'htmlconstants', 'aspose.words_foss.rw.html', 'htmlconstants')
    WarningType = _lazy_import(globals(), 'WarningType', 'aspose.words_foss.model.document.warningtype', 'WarningType')


class HtmlReader_partial_part_3:
    def end_comment(self, commentId: int) -> None:
        comment = self._HtmlReader__comments[commentId]
        if self._HtmlReader__comment_range_ends.contains_key(commentId):
            comment_range_end = self._HtmlReader__comment_range_ends[commentId]
            comment_range_end.remove()
            comment.remove()
        else:
            comment_range_end = CommentRangeEnd(self._HtmlReader__builder.document, comment.id)
            self._HtmlReader__comment_range_ends.add(commentId, comment_range_end)

        self._HtmlReader__builder.insert_node(comment_range_end)
        self._HtmlReader__builder.insert_node(comment)

    def get_header_footer_type_value(self, node: HtmlElementNode) -> str:
        header_footer_type = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.HeaderFooterType)
        if header_footer_type == "":
            header_footer_type = node.attributes.get_attribute_value(
                htmlconstants.HeaderFooterTypeAttribute, "")

        return header_footer_type

    def handle_comment_div(self, node: HtmlElementNode, isStart: bool) -> bool:
        div_id = node.attributes.get_attribute_value("id", "")
        if div_id.startswith(htmlconstants.CommentIdPrefix):
            comment_id = self.try_parse_comment_id_number(div_id)
            if comment_id <= 0:
                if isStart:
                    self.warn(
                        WarningType.MajorFormattingLoss,
                        (
    "Can't parse comment id from '{0}'. Positive integer is expected after prefix '{1}'. Comment's "
    "content has been treated as regular document's subtree."
).format(div_id, htmlconstants.CommentIdPrefix))

                return True

            if self._HtmlReader__comments[comment_id] is None:
                if isStart:
                    self.warn(
                        WarningType.MajorFormattingLoss,
                        "There is no comment with comment id '{0}'. Comment's content has been treated as regular document's subtree.".format(
                            comment_id))

                return True

            if isStart:
                current_comment = self._HtmlReader__comments[comment_id]
                element_declarations = self._HtmlReader__style_resolver.element_declarations
                author = element_declarations.get_string(htmlconstants.CommentAuthor)
                initial = element_declarations.get_string(htmlconstants.CommentInitial)
                date_time_str = element_declarations.get_string(htmlconstants.CommentDateTime)
                if (author == "") and (initial == "") and (date_time_str == ""):
                    # Try to read roundtrip information saved in old data-* format.
                    author = node.attributes.get_attribute_value(
                        htmlconstants.CommentAuthorDataAttribute, "")
                    initial = node.attributes.get_attribute_value(
                        htmlconstants.CommentInitialDataAttribute, "")
                    date_time_str = node.attributes.get_attribute_value(
                        htmlconstants.CommentDateTimeDataAttribute, "")

                current_comment.author = author
                current_comment.initial = initial
                date_time = formatterpal.xml_to_date_time(date_time_str)
                if date_time != datetime.datetime.min:
                    current_comment.local_date_time = date_time

                parent_comment_id = self.try_parse_comment_id_number(
                    element_declarations.get_identifier(htmlconstants.CommentParentId))
                if parent_comment_id > 0:
                    parent = self._HtmlReader__comments[parent_comment_id]
                    # Protect against references to unknown comments and references to self.
                    if (parent is not None) and (parent.id != current_comment.id):
                        current_comment.parent_id = parent.id

                is_done = (element_declarations.get_identifier(htmlconstants.CommentDone)
                           == htmlconstants.CommentDoneYes)
                current_comment.done = is_done

                self._HtmlReader__paragraph_arranger.remember_current_paragraph_and_move_to(
                    current_comment.first_paragraph)
            else:
                self._HtmlReader__paragraph_arranger.restore_current_paragraph_if_needed()

            return True

        return False

    def handle_comment_end_span(self) -> bool:
        comment_end_name = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.CommentEnd)
        if comment_end_name == "":
            return False

        comment_id = formatterpal.try_parse_int(
            comment_end_name[len(htmlconstants.CommentReferenceIdPrefix):])
        if comment_id == -2147483648:
            self.warn(
                WarningType.DataLoss,
                (
    "Can't parse comment id from '{0}' in span element. Positive integer is expected after prefix '"
    "{1}'. Original comment's end position possibly has been lost."
).format(comment_end_name, htmlconstants.CommentReferenceIdPrefix))
        else:
            if self._HtmlReader__comments.contains_key(comment_id):
                # Comment boundaries are hard to preserve during reordering by the Unicode bidirectional algorithm (UBA),
                # so at the moment comment contents are isolated from the UBA to make sure it is reordered as a whole.
                self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()

                self.end_comment(comment_id)
                self._HtmlReader__fully_processed_comments.append(comment_id)

        return True

    def handle_comment_span(self) -> bool:
        return self.handle_comment_start_span() or self.handle_comment_end_span()

    def handle_comment_start_span(self) -> bool:
        comment_start_name = self._HtmlReader__style_resolver.element_declarations.get_identifier(
            htmlconstants.CommentStart)
        if comment_start_name == "":
            return False

        comment_id = formatterpal.try_parse_int(
            comment_start_name[len(htmlconstants.CommentReferenceIdPrefix):])
        if comment_id == -2147483648:
            self.warn(
                WarningType.DataLoss,
                (
    "Can't parse comment id from '{0}' in span element. Positive integer is expected after prefix '"
    "{1}'. Original comment's start position possibly has been lost."
).format(comment_start_name, htmlconstants.CommentReferenceIdPrefix))
        else:
            if not self._HtmlReader__comments.contains_key(comment_id):
                # Comment boundaries are hard to preserve during reordering by the Unicode bidirectional algorithm (UBA),
                # so at the moment comment contents are isolated from the UBA to make sure it is reordered as a whole.
                self._HtmlReader__bidi_text_arranger.rearrange_and_write_text()
                self.start_comment(comment_id)

        return True

    def handle_footnote_div(self, footnotes: IntToObjDictionary[Footnote], footnoteIdPrefix: str,
                            node: HtmlElementNode, isStart: bool) -> bool:
        div_id = node.attributes.get_attribute_value("id", "")
        if div_id.startswith(footnoteIdPrefix):
            footnote_id = formatterpal.try_parse_int(div_id[len(footnoteIdPrefix):])
            if (footnote_id == -2147483648) or (footnote_id <= 0):
                if isStart:
                    self.warn(
                        WarningType.MajorFormattingLoss,
                        (
    "Can't parse footnote id from '{0}'. Positive integer is expected after prefix '{1}'. Footnotes"
    "'s content has been treated as regular document's subtree."
).format(div_id, footnoteIdPrefix))

                return True

            footnote = footnotes[footnote_id]
            if footnote is None:
                if isStart:
                    self.warn(
                        WarningType.MajorFormattingLoss,
                        "There is no footnote with footnote id '{0}'. Footnote's content has been treated as regular document's subtree.".format(
                            footnote_id))

                return True

            if isStart:
                self._HtmlReader__current_footnote = footnote

                footnote_is_auto_value = self._HtmlReader__style_resolver.element_declarations.get_number(
                    htmlconstants.FootnoteIsAuto)
                if mathutil.is_min_value(footnote_is_auto_value):
                    footnote_is_auto = node.attributes.get_attribute_value(
                        htmlconstants.FootnoteIsAutoAttribute, -1)
                elif math.isnan(footnote_is_auto_value):
                    footnote_is_auto = 0
                else:
                    # (int) of a double truncates toward zero and saturates to the int range.
                    footnote_is_auto = int(
                        max(-2147483648.0, min(2147483647.0, footnote_is_auto_value)))

                if (footnote_is_auto != 0) and (footnote_is_auto != 1):
                    self.warn(
                        WarningType.MinorFormattingLoss,
                        "Can't determine if footnote with footnote id '{0}' is auto. Footnote has been treated as having custom mark.".format(
                            footnote_id))
                    self._HtmlReader__current_footnote.is_auto = False
                else:
                    self._HtmlReader__current_footnote.is_auto = footnote_is_auto != 0

                self._HtmlReader__paragraph_arranger.remember_current_paragraph_and_move_to(
                    self._HtmlReader__current_footnote.first_paragraph)
            else:
                self._HtmlReader__current_footnote = None
                self._HtmlReader__paragraph_arranger.restore_current_paragraph_if_needed()

            return True

        return False

    def handle_header_footer_div(self, node: HtmlElementNode, isStart: bool) -> bool:
        header_footer_type_value = self.get_header_footer_type_value(node)
        ok, header_footer_type = self.try_parse_header_footer_type(header_footer_type_value)
        if not ok:
            return False

        if isStart:
            # A header (footer) instance is created here, but it will be inserted into the document only after
            # the whole header (footer) is parsed. This allows to simply discard linked headers (footers).
            header_footer = HeaderFooter(self._HtmlReader__builder.document, header_footer_type)
            header_footer.append_child(Paragraph(self._HtmlReader__builder.document))
            self._HtmlReader__builder.current_section.headers_footers.add(header_footer)

            # During export to HTML, the user decided that first-page header and footer were more important than primary
            # ones. We reflect this decision in the imported document.
            different_first_page_value = self._HtmlReader__style_resolver.element_declarations.get_identifier(
                htmlconstants.HeaderFooterDifferentFirstPage)
            if ((different_first_page_value == htmlconstants.HeaderFooterDifferentFirstPageTrue) or
                    (header_footer_type == HeaderFooterType.HeaderFirst) or
                    (header_footer_type == HeaderFooterType.FooterFirst)):
                self._HtmlReader__builder.current_section.sect_pr.different_first_page_header_footer = True

            self._HtmlReader__paragraph_arranger.remember_current_paragraph_and_move_to(
                header_footer.first_paragraph)
        else:
            self._HtmlReader__paragraph_arranger.restore_current_paragraph_if_needed()

        return True

    def is_ignored_header_footer_div(self, node: HtmlElementNode, isStart: bool) -> bool:
        # This method processes only opening div tags.
        if not isStart:
            return False

        # Divs that represent linked headers/footers must be ignored. In the document model, if a header/footer is null,
        # it is inherited from the previous section by default (becomes linked).
        header_footer_type_value = self.get_header_footer_type_value(node)
        if header_footer_type_value == htmlconstants.HeaderFooterTypeLinked:
            return True

        # If we cannot parse header/footer type, it is not a header/footer div.
        ok, header_footer_type = self.try_parse_header_footer_type(header_footer_type_value)
        if not ok:
            return False

        # WORDSNET-25722 We must process headers and footers only if we're inserting into the document's body (main text)
        # story. If we're inserting into any other story (for example, into a existing header or a footer), we must ignore
        # header/footer divs declared in HTML.
        # Note that CurrentStory may also be null here.
        body = self._HtmlReader__builder.current_story
        if not isinstance(body, Body):
            return True

        current_section = body.parent_section
        if current_section is None:
            return True

        # If there is already another header/footer of this type in the current section, the header/footer div
        # must be discarded.
        is_duplicate = current_section.headers_footers[header_footer_type] is not None
        if is_duplicate:
            warning = "A duplicate header/footer of type '{0}' has been ignored.".format(
                header_footer_type_value)
            self.warn(WarningType.DataLoss, warning)

        return is_duplicate

    def start_comment(self, commentId: int) -> None:
        comment = Comment(self._HtmlReader__builder.document)
        self._HtmlReader__comments.add(commentId, comment)
        comment_range_start = CommentRangeStart(self._HtmlReader__builder.document, comment.id)
        self._HtmlReader__builder.insert_node(comment_range_start)
        comment.append_child(Paragraph(self._HtmlReader__builder.document))

    @staticmethod
    def try_parse_comment_id_number(commentId: str) -> int:
        if stringutil.has_chars(commentId) and (len(commentId) > len(htmlconstants.CommentIdPrefix)):
            number_substring = commentId[len(htmlconstants.CommentIdPrefix):]
            number = formatterpal.try_parse_int(number_substring)
            if number > 0:
                return number
        return -2147483648

    @staticmethod
    def try_parse_header_footer_type(headerFooterTypeValue: str) -> tuple[bool, HeaderFooterType]:
        if headerFooterTypeValue == htmlconstants.HeaderFooterTypeHeaderPrimary:
            header_footer_type = HeaderFooterType.HeaderPrimary
        elif headerFooterTypeValue == htmlconstants.HeaderFooterTypeHeaderFirst:
            header_footer_type = HeaderFooterType.HeaderFirst
        elif headerFooterTypeValue == htmlconstants.HeaderFooterTypeFooterPrimary:
            header_footer_type = HeaderFooterType.FooterPrimary
        elif headerFooterTypeValue == htmlconstants.HeaderFooterTypeFooterFirst:
            header_footer_type = HeaderFooterType.FooterFirst
        else:
            # Set default value.
            return False, HeaderFooterType.HeaderEven

        return True, header_footer_type

    def warn_if_document_is_fixed_page_html(self) -> None:
        # WORDSNET-25035 Detect if we're loading a fixed-page HTML document and warn customers about formatting loss.
        if self._HtmlReader__fixed_page_format_detector.is_fixed_page_html:
            self.warn(
                WarningType.MajorFormattingLoss,
                "The document is fixed-page HTML. Its structure may not be loaded correctly.")