from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.foundation.base import stringutil
    from aspose.words_foss.rw.markdown.block import Block
    from aspose.words_foss.rw.markdown.blocktype import BlockType
    from aspose.words_foss.rw.markdown.containerblock import ContainerBlock
    from aspose.words_foss.rw.markdown.delimiter import Delimiter
    from aspose.words_foss.rw.markdown.delimiterrun import DelimiterRun
    from aspose.words_foss.rw.markdown.delimitertype import DelimiterType
    from aspose.words_foss.rw.html.parser.features import Features
    from aspose.words_foss.rw.markdown.htmltagblock import HtmlTagBlock
    from aspose.words_foss.rw.html.parser.htmltokenizer import HtmlTokenizer
    from aspose.words_foss.rw.html.parser.htmltokentype import HtmlTokenType
    from aspose.words_foss.rw.markdown.inlineblock import InlineBlock
    from aspose.words_foss.rw.markdown.linkedlist import LinkedList
    from aspose.words_foss.model.loading.markdownloadoptions import MarkdownLoadOptions
    from aspose.words_foss.model.text import controlchar
    from aspose.words_foss.rw.markdown import markdownutil
else:
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    Block = _lazy_import(globals(), 'Block', 'aspose.words_foss.rw.markdown.block', 'Block')
    BlockType = _lazy_import(globals(), 'BlockType', 'aspose.words_foss.rw.markdown.blocktype', 'BlockType')
    ContainerBlock = _lazy_import(globals(), 'ContainerBlock', 'aspose.words_foss.rw.markdown.containerblock', 'ContainerBlock')
    DelimiterRun = _lazy_import(globals(), 'DelimiterRun', 'aspose.words_foss.rw.markdown.delimiterrun', 'DelimiterRun')
    DelimiterType = _lazy_import(globals(), 'DelimiterType', 'aspose.words_foss.rw.markdown.delimitertype', 'DelimiterType')
    Features = _lazy_import(globals(), 'Features', 'aspose.words_foss.rw.html.parser.features', 'Features')
    HtmlTagBlock = _lazy_import(globals(), 'HtmlTagBlock', 'aspose.words_foss.rw.markdown.htmltagblock', 'HtmlTagBlock')
    HtmlTokenizer = _lazy_import(globals(), 'HtmlTokenizer', 'aspose.words_foss.rw.html.parser.htmltokenizer', 'HtmlTokenizer')
    HtmlTokenType = _lazy_import(globals(), 'HtmlTokenType', 'aspose.words_foss.rw.html.parser.htmltokentype', 'HtmlTokenType')
    InlineBlock = _lazy_import(globals(), 'InlineBlock', 'aspose.words_foss.rw.markdown.inlineblock', 'InlineBlock')
    LinkedList = _lazy_import(globals(), 'LinkedList', 'aspose.words_foss.rw.markdown.linkedlist', 'LinkedList')
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    markdownutil = _lazy_import(globals(), 'markdownutil', 'aspose.words_foss.rw.markdown', 'markdownutil')


class InlineContainerBlock_partial_part_1:
    """Part 1 of InlineContainerBlock: the inline parsing members, mixed into InlineContainerBlock."""

    def append_inline(self, text: str) -> None:
        if not stringutil.has_chars(text):
            return

        parent_block = self.get_deepest_opened_child_block()
        if parent_block is None:
            parent_block = self

        parent_type = parent_block.type_
        if parent_type in (BlockType.IndentedCode, BlockType.FencedCode, BlockType.InlineCode):
            text_to_append = text
        elif parent_type == BlockType.LinkText:
            parent_block.set_raw_text(text)
            text_to_append = markdownutil.unescape_markup_symbols(text)
        elif parent_type == BlockType.ImageDescription:
            parent_block.set_raw_text(text)
            text_to_append = markdownutil.unescape_markup_symbols(text)
        elif parent_type == BlockType.LinkDestination:
            text_to_append = text.replace(markdownutil.SoftLineBreakChar, controlchar.LineBreakChar)
        else:
            from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock

            parsed_text = InlineContainerBlock.parse_hard_line_breaks(text)
            text_to_append = markdownutil.unescape_markup_symbols(parsed_text)

        # Finally, append inline block with a non-empty text.
        if len(text_to_append) == 0:
            return

        # Don't split to HTML inlines for these block types.
        if (parent_type == BlockType.IndentedCode or
                parent_type == BlockType.FencedCode or
                parent_type == BlockType.InlineCode or
                parent_type == BlockType.LinkDestination or
                parent_type == BlockType.Autolink):
            inline_block = InlineBlock(text_to_append)
            if not self.try_append(inline_block):
                self.add(inline_block)
        else:
            # WORDSNET-27290 Implemented loading of raw HTML blocks.
            inline_blocks = self.get_inlines(text_to_append)
            for inline_block in inline_blocks:
                if not self.try_append(inline_block):
                    self.add(inline_block)

    def can_be_linked(self, openingDelimiter: Delimiter, closingDelimiter: Delimiter) -> bool:
        if openingDelimiter is None or closingDelimiter is None:
            return False

        if closingDelimiter.type_ == DelimiterType.AutoLinkClosing:
            from aspose.words_foss.rw.markdown.autolinkinlineblock import AutolinkInlineBlock

            if not AutolinkInlineBlock.is_valid(openingDelimiter, closingDelimiter):
                return False

        if closingDelimiter.type_ == DelimiterType.LinkTextClosing:
            opening_type = openingDelimiter.type_
            if opening_type == DelimiterType.ImageDescriptionOpening:
                return self.can_be_linked_image_description_delimiters(openingDelimiter, closingDelimiter)
            if opening_type == DelimiterType.FootnoteOpening:
                return True
            if opening_type == DelimiterType.LinkTextOpening:
                return self.can_be_linked_link_text_delimiters(openingDelimiter, closingDelimiter)
            return False

        return True

    @staticmethod
    def get_delimiter_runs(text: str, loadOptions: MarkdownLoadOptions) -> list[DelimiterRun]:
        delimiter_runs = []

        start = 0
        while start < len(text):
            delimiter_run = DelimiterRun(loadOptions)
            if delimiter_run.try_parse(text, start):
                delimiter_runs.append(delimiter_run)
                start += delimiter_run.length
            else:
                # If the delimiter was not parsed because it is escaped, skip the escaped
                # character. Otherwise there are no more delimiter runs to find.
                if delimiter_run.is_escaped:
                    start = delimiter_run.start + 1
                else:
                    break

        return delimiter_runs

    @staticmethod
    def get_delimiters(delimiterRuns: list[DelimiterRun]) -> LinkedList:
        delimiters = LinkedList()

        for delimiter_run in delimiterRuns:
            for delimiter in delimiter_run.delimiters:
                if delimiter.is_valid:
                    delimiters.append(delimiter)
                    delimiters.move_object_safe(delimiter)

        return delimiters

    @staticmethod
    def get_inlines(text: str) -> list[Block]:
        inline_blocks = []

        tokenizer = HtmlTokenizer(text, Features())

        # No valid HTML token, but a non-empty string was passed.
        token = tokenizer.next_token(False)
        if token.type_ == HtmlTokenType.EndOfFile:
            inline_blocks.append(InlineBlock(text))
            return inline_blocks

        # Process HTML tokens.
        while token.type_ != HtmlTokenType.EndOfFile:
            if token.type_ == HtmlTokenType.Tag:
                # HtmlToken does not keep the order of arguments, so for a correct <http> tag
                # we assume exactly one attribute; otherwise fall back to a general inline block.
                if token.name.upper().startswith("HTTP") and token.attributes.count != 1:
                    inline_blocks.append(InlineBlock(text))
                else:
                    inline_blocks.append(HtmlTagBlock(token))
            elif token.type_ == HtmlTokenType.Text:
                inline_blocks.append(InlineBlock(token.text))

            token = tokenizer.next_token(False)

        return inline_blocks

    @staticmethod
    def get_substring(text: str, delimiterBefore: Delimiter, delimiterAfter: Delimiter) -> str:
        start_idx = 0 if delimiterBefore is None else delimiterBefore.end + 1
        length = (len(text) if delimiterAfter is None else delimiterAfter.start) - start_idx

        if length == 0:
            return ""

        if length == len(text):
            return text

        return text[start_idx:start_idx + length]

    @overload
    def link(self, delimiters: LinkedList, /) -> None: ...
    @overload
    def link(openingDelimiter: Delimiter, closingDelimiter: Delimiter, delimiters: LinkedList, /) -> None: ...
    def link(self, delimiters: LinkedList | Delimiter, closingDelimiter: Delimiter = ..., delimiters_3: LinkedList = ..., /) -> None:
        from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock

        if not isinstance(self, InlineContainerBlock):
            # Static form Link(openingDelimiter, closingDelimiter, delimiters):
            # InlineContainerBlock.link(a, b, c) binds a to self, b to delimiters and c to closingDelimiter.
            opening_delimiter = self
            closing_delimiter = delimiters
            pair_delimiters = closingDelimiter

            # When delimiters are linked into a pair their lengths may differ,
            # so one delimiter may remain from the pair.
            remained_delimiter = closing_delimiter.link(opening_delimiter)

            if remained_delimiter is not None:
                if remained_delimiter.end < opening_delimiter.start:
                    # Remained from the opening: insert it before the opening.
                    pair_delimiters.move_object_safe(opening_delimiter)
                    pair_delimiters.insert(remained_delimiter)
                else:
                    # Remained after the closing: insert it after the closing.
                    pair_delimiters.move_object_safe(closing_delimiter)
                    pair_delimiters.append(remained_delimiter)

                pair_delimiters.move_object_safe(closing_delimiter)

            # Unlink previously linked delimiters inside the new pair in accordance with their priority.
            InlineContainerBlock.un_link(opening_delimiter, closing_delimiter)

            # Each type of delimiter has a maximum allowed length in a linked state.
            opening_delimiter.split(pair_delimiters)
            return

        # Instance form Link(LinkedList delimiters).
        delimiters.reset()
        while delimiters.move_next():
            closing_delimiter = delimiters.current.get_potential_closing_forward()
            if closing_delimiter is not None:
                delimiters.move_object(closing_delimiter)

                opening_delimiter = closing_delimiter.get_potential_opening_backward()
                if self.can_be_linked(opening_delimiter, closing_delimiter):
                    InlineContainerBlock.link(opening_delimiter, closing_delimiter, delimiters)
                    # A link consists of a LinkText (or ImageDescription) and a LinkDestination.
                    if (opening_delimiter.type_ == DelimiterType.LinkDestinationOpening or
                            opening_delimiter.type_ == DelimiterType.LinkTextOpening):
                        InlineContainerBlock.link_link_text(opening_delimiter, delimiters)

    @staticmethod
    def link_link_text(linkOpening: Delimiter, delimiters: LinkedList) -> None:
        from aspose.words_foss.rw.markdown.inlinecontainerblock import InlineContainerBlock


        link_text_closing = linkOpening.get_link_text_closing()
        if link_text_closing is None:
            return

        if link_text_closing.is_linked:
            linked = link_text_closing.linked_delimiter
            if linked.type_ == DelimiterType.FootnoteOpening:
                link_text_opening = linked.link_text_opening
            else:
                link_text_opening = linked
        else:
            link_text_opening = link_text_closing.get_potential_opening_backward()

        if link_text_opening is None:
            return

        InlineContainerBlock.link(link_text_opening, link_text_closing, delimiters)

        # Now link the delimiters inside the just-linked LinkText.
        start = link_text_opening.next_node
        # In case the link text is an ImageDescription, skip the LinkText delimiter following it.
        if link_text_opening.type_ == DelimiterType.ImageDescriptionOpening:
            start = start.next_node

        while start is not link_text_closing:
            if start.is_not_included:
                # Step over a delimiter that is not included, so the scan always advances.
                start = start.next_node
                continue

            # Find a closing delimiter located before the end of the link text.
            closing = start.get_potential_closing_forward()
            if closing is None or not closing.is_before(link_text_closing):
                break

            # Find an opening delimiter located after the start of the link text.
            opening = closing.get_potential_opening_backward()
            if opening is not None and link_text_opening.is_before(opening):
                InlineContainerBlock.link(opening, closing, delimiters)
                # A link consists of a LinkText (or ImageDescription) and a LinkDestination.
                if opening.type_ == DelimiterType.LinkDestinationOpening:
                    InlineContainerBlock.link_link_text(opening, delimiters)

                start = closing.next_node
            else:
                start = start.next_node

    def open_parent_quotes(self) -> None:
        self.open_parents(BlockType.Quote)

    @overload
    def parse(self) -> None: ...
    @overload
    def parse(self, txtLine: str, start: int, /) -> bool: ...
    def parse(self, txtLine: str = ..., start: int = ..., /) -> None | bool:
        if txtLine is not ...:
            return Block.parse(self, txtLine, start)
        inline_text = self.get_inline_text()
        delimiters = self.get_delimiters(self.get_delimiter_runs(inline_text, self.load_options))

        self.link(delimiters)
        self.process_delimiters(delimiters, inline_text)

        # No need to keep text lines in memory after they were parsed as inlines.
        self.content_lines.clear()
        self.remove_all_parts()

    def process_delimiters(self, delimiters: LinkedList, text: str) -> None:
        delimiters.reset()

        prev_linked_delimiter = None

        inline_containers = []
        unresolved_links = []

        while delimiters.move_next():
            cur_linked_delimiter = delimiters.current
            if cur_linked_delimiter.is_linked:
                # The text of an ImageDescription resides inside its corresponding LinkText.
                if (prev_linked_delimiter is not None and
                        prev_linked_delimiter.type_ == DelimiterType.ImageDescriptionOpening):
                    prev_linked_delimiter = prev_linked_delimiter.link_text_opening

                # The text before a FootnoteReference resides before its corresponding LinkText.
                if cur_linked_delimiter.type_ == DelimiterType.FootnoteOpening:
                    text_end_delimiter = cur_linked_delimiter.link_text_opening
                else:
                    text_end_delimiter = cur_linked_delimiter

                inline_text = self.get_substring(text, prev_linked_delimiter, text_end_delimiter)

                # Append the text located before the current delimiter.
                self.append_inline(markdownutil.un_escape(inline_text).to_string())

                if cur_linked_delimiter.is_opening:
                    inline_container = cur_linked_delimiter.to_block()
                    inline_containers.append(inline_container)
                    if not self.try_append(inline_container):
                        self.add(inline_container)
                else:
                    # A closing delimiter is never met before its opening.

                    inline_container = inline_containers.pop()
                    inline_container.close()

                    # Resolve LinkDefinitions.
                    if (inline_container.type_ == BlockType.LinkText or
                            inline_container.type_ == BlockType.ImageDescription):
                        if inline_container.resolve(self.document.link_definitions, unresolved_links):
                            inline_container.remove()

                    # Resolve FootnoteReference.
                    if inline_container.type_ == BlockType.FootnoteReference:
                        inline_container.resolve(self.document.footnote_definitions)

                prev_linked_delimiter = cur_linked_delimiter

        while len(unresolved_links) > 0:
            link_text_block = unresolved_links.pop()
            if not link_text_block.has_link_destination():
                link_text_block.expand_inline_link_text()

        # Process the last piece of text.
        inline_text = self.get_substring(text, prev_linked_delimiter, None)
        self.append_inline(markdownutil.un_escape(inline_text).to_string())

    def try_append(self, block: Block) -> bool:
        block_type = block.type_
        if block_type == BlockType.IndentedCode or block_type == BlockType.Paragraph:
            # The block may be inside a Quote: reopen the parent Quotes so it can be appended into them.
            self.open_parent_quotes()

            # Merge the contents (lazy continuation).
            self.content_lines.append(block.content_line)
            return True

        if block_type == BlockType.EndOfLine:
            # An EOL does not interrupt anything.
            self.add(block)
            return True

        return ContainerBlock.try_append(self, block)

    @staticmethod
    def un_link(a: Delimiter, b: Delimiter) -> None:
        start = a if a.is_before(b) else b
        end = b if a.is_before(b) else a

        # Skip the range bounds: move to the next node immediately.
        start = start.next_node
        while start is not end:
            if start.is_linked and start.priority < a.unlink_priority:
                start.un_link()

            start = start.next_node