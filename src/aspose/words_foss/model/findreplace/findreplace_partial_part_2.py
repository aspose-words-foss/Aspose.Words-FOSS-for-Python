from __future__ import annotations
import re
from functools import cmp_to_key
from typing import overload

from aspose.words_foss.model.text.controlchar import ColumnBreakChar
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from aspose.words_foss.model.markup.smarttag import SmartTag
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.findreplace.findreplacedirection import FindReplaceDirection
    from aspose.words_foss.model.findreplace.findreplaceindexer import FindReplaceIndexer
    from aspose.words_foss.model.findreplace.ireplacingcallback import IReplacingCallback
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.nodelevel import NodeLevel
    from aspose.words_foss.model.findreplace.replaceaction import ReplaceAction
    from aspose.words_foss.model.findreplace.replacingargs import ReplacingArgs
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper import replace_data_bound_content
    from aspose.words_foss.model.document.suspendedrevisiontypes import SuspendedRevisionTypes
    from aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument import SuspendMappedCustomXmlUpdateDocument
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    FindReplaceDirection = _lazy_import(globals(), 'FindReplaceDirection', 'aspose.words_foss.model.findreplace.findreplacedirection', 'FindReplaceDirection')
    FindReplaceIndexer = _lazy_import(globals(), 'FindReplaceIndexer', 'aspose.words_foss.model.findreplace.findreplaceindexer', 'FindReplaceIndexer')
    NodeLevel = _lazy_import(globals(), 'NodeLevel', 'aspose.words_foss.model.nodes.nodelevel', 'NodeLevel')
    ReplaceAction = _lazy_import(globals(), 'ReplaceAction', 'aspose.words_foss.model.findreplace.replaceaction', 'ReplaceAction')
    ReplacingArgs = _lazy_import(globals(), 'ReplacingArgs', 'aspose.words_foss.model.findreplace.replacingargs', 'ReplacingArgs')
    replace_data_bound_content = _lazy_import(globals(), 'replace_data_bound_content', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper', 'replace_data_bound_content')
    SuspendedRevisionTypes = _lazy_import(globals(), 'SuspendedRevisionTypes', 'aspose.words_foss.model.document.suspendedrevisiontypes', 'SuspendedRevisionTypes')
    SuspendMappedCustomXmlUpdateDocument = _lazy_import(globals(), 'SuspendMappedCustomXmlUpdateDocument', 'aspose.words_foss.model.document.suspendmappedcustomxmlupdatedocument', 'SuspendMappedCustomXmlUpdateDocument')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


class FindReplace_partial_part_2:

    def delete_special_char(self, start: int, ch: str) -> None:
        node = self._FindReplace__indexer.get_node_by_position(start)

        if ch == FindReplaceIndexer.ParagraphBreakChar:
            self.delete_paragraph_break(node)
        elif ch == FindReplaceIndexer.SectionBreakChar:
            self.delete_section_break(node)
        elif ch == FindReplaceIndexer.CellBreakChar:
            # Do nothing.
            pass
        elif ch == FindReplaceIndexer.ShapeChar:
            # Do nothing.
            pass
        else:
            # Unexpected special character.
            pass

    @property
    def is_find_whole_words_only(self) -> bool:
        return (self._FindReplace__options is not None) and (self._FindReplace__options.find_whole_words_only)

    @property
    def is_forward(self) -> bool:
        return (self._FindReplace__options is None) or (
            self._FindReplace__options.direction == FindReplaceDirection.Forward
        )

    @property
    def is_multiline(self) -> bool:
        return (self._FindReplace__pattern is not None) and ((self._FindReplace__pattern.flags & re.MULTILINE) != 0)

    @staticmethod
    def is_special_char(ch: str) -> bool:
        return ch in (
            FindReplaceIndexer.ParagraphBreakChar,
            FindReplaceIndexer.SectionBreakChar,
            FindReplaceIndexer.CellBreakChar,
            FindReplaceIndexer.ShapeChar,
        )

    @property
    def is_use_substitutions(self) -> bool:
        return (self._FindReplace__options is not None) and (self._FindReplace__options.use_substitutions)

    @overload
    def is_word_boundary(self, match: re.Match[str], lineStart: int, /) -> bool: ...
    @overload
    def is_word_boundary(c: str, /) -> bool: ...
    def is_word_boundary(self, match: re.Match[str] | str, lineStart: int = ..., /) -> bool:
        from aspose.words_foss.model.findreplace.findreplace import FindReplace

        def char_is_boundary(c: str) -> bool:
            return (
                c == " "
                or c == "\t"
                or c == FindReplaceIndexer.ParagraphBreakChar
                or c == FindReplaceIndexer.SectionBreakChar
                or c == FindReplaceIndexer.CellBreakChar
                # WORDSNET-25588 Consider column break as word boundary.
                or c == ColumnBreakChar
                or c in FindReplace._FindReplace__word_boundary_symbols
            )

        if not isinstance(self, FindReplace):
            # The static overload: the character is the first argument.
            return char_is_boundary(self)

        text = self._FindReplace__indexer.text
        pos = match.start() + lineStart
        if pos > 0 and not char_is_boundary(text[pos - 1]):
            return False

        # WORDSNET-21639 Check the position is less than length of text.
        pos += match.end() - match.start()
        if pos < text.length and not char_is_boundary(text[pos]):
            return False

        return True

    def replace(self) -> int:
        with SuspendTrackRevisionsDocument(self._FindReplace__doc, SuspendedRevisionTypes.Move):
            with SuspendMappedCustomXmlUpdateDocument(self._FindReplace__doc):
                return self.replace_core(self._FindReplace__root_node)

    def replace_core(self, root: Node) -> int:
        from aspose.words_foss.model.findreplace.findreplace import FindReplace

        # WORDSNET-14691 Replace content of CustomXML/Core properties if SDT is data bound.
        # WORDSNET-24241 Added new option to control the behavior.
        if (
            root is not None
            and not self._FindReplace__options.ignore_structured_document_tags
            and root.node_type == NodeType.StructuredDocumentTag
        ):
            sdt = root
            replace_data_bound_content(sdt, self._FindReplace__pattern, self._FindReplace__replace_with)

        if self._FindReplace__node_range is None:
            self._FindReplace__indexer = FindReplaceIndexer(root, self._FindReplace__options)
        else:
            self._FindReplace__indexer = FindReplaceIndexer(
                self._FindReplace__node_range, root, self._FindReplace__options
            )

        replace_count = 0

        # WORDSNET-24783 There can be situation when Indexer text is empty, but PendingList is not.
        if self._FindReplace__indexer.text.length != 0:
            # WORDSNET-20212 Split text to lines manually when regex option Multiline is enabled.
            # WORDSNET-21588 Split text only when there are any of the anchors (^ or $) specified in pattern.
            if self.is_multiline and any(
                a in self._FindReplace__pattern.pattern for a in FindReplace._FindReplace__anchors
            ):
                start = 0
                special = self._FindReplace__indexer.special_positions
                i = 0
                while i < special.count:
                    break_position = special[i]
                    line_text = self._FindReplace__indexer.text.substring(start, break_position - start + 1)
                    replace_count += self.replace_line(line_text, start)

                    start = break_position + 1
                    i += 1
            else:
                replace_count = self.replace_line(self._FindReplace__indexer.text.as_string, 0)

        # Process headers/footers/textboxes/comments/cells content separately from document content.
        pending_list = self._FindReplace__indexer.pending_list
        if len(pending_list) != 0:
            self.sort_pending_list(pending_list)
            for node in pending_list:
                replace_count += self.replace_core(node)

        return replace_count

    def replace_line(self, line: str, lineStart: int) -> int:

        def expand(m: re.Match[str], template: str) -> str:
            # .NET Match.Result substitutions: $$, $&, $`, $', $+, $_, $n, $nn and ${name}
            text = m.string
            groups = m.re.groups
            out = []
            i = 0
            n = len(template)
            while i < n:
                c = template[i]
                if c != "$" or i + 1 >= n:
                    out.append(c)
                    i += 1
                    continue
                d = template[i + 1]
                if d == "$":
                    out.append("$")
                    i += 2
                elif d == "&":
                    out.append(m.group(0))
                    i += 2
                elif d == "`":
                    out.append(text[: m.start()])
                    i += 2
                elif d == "'":
                    out.append(text[m.end():])
                    i += 2
                elif d == "+":
                    out.append((m.group(groups) or "") if groups > 0 else "")
                    i += 2
                elif d == "_":
                    out.append(text)
                    i += 2
                elif "0" <= d <= "9":
                    num = int(d)
                    width = 1
                    if i + 2 < n and "0" <= template[i + 2] <= "9" and int(template[i + 1:i + 3]) <= groups:
                        num = int(template[i + 1:i + 3])
                        width = 2
                    if num <= groups:
                        out.append(m.group(num) or "")
                        i += 1 + width
                    else:
                        out.append(c)
                        i += 1
                elif d == "{":
                    close = template.find("}", i + 2)
                    name = template[i + 2:close] if close >= 0 else ""
                    key = None
                    if close >= 0:
                        if name in m.re.groupindex:
                            key = name
                        elif name.isdecimal() and int(name) <= groups:
                            key = int(name)
                    if key is not None:
                        out.append(m.group(key) or "")
                        i = close + 1
                    else:
                        out.append(c)
                        i += 1
                else:
                    out.append(c)
                    i += 1
            return "".join(out)

        matches = list(self._FindReplace__pattern.finditer(line))

        step = 1 if self.is_forward else -1
        i = 0 if self.is_forward else len(matches) - 1
        remaining_matches = len(matches)

        replace_count = 0

        while remaining_matches > 0:
            action = ReplaceAction.Replace
            replace_with = self._FindReplace__replace_with

            match = matches[i]

            # WORDSNET-21588 We have to use match offset relative to the whole text instead of the current line.
            cur_match_index = match.start() + lineStart

            # WORDSNET-23258 Check option before call to ReplacingCallback to avoid calling it for matches
            # that are not permit 'WholeWordsOnly' option restriction.
            if self.is_find_whole_words_only and not self.is_word_boundary(match, lineStart):
                action = ReplaceAction.Skip

            if self.replacing_callback is not None and action == ReplaceAction.Replace:
                match_node = self._FindReplace__indexer.get_node_by_position(cur_match_index)
                match_offset = cur_match_index - self._FindReplace__indexer.get_node_start_by_position(
                    cur_match_index
                )

                # WORDSNET-28070 Added a new replacing arg to get match end node.
                end_index = cur_match_index + (match.end() - match.start())
                match_end_node = self._FindReplace__indexer.get_node_by_position(end_index)

                args = ReplacingArgs(
                    match, match_offset, match_node, match_end_node, self._FindReplace__replace_with
                )
                action = self.replacing_callback.replacing(args)
                replace_with = self.replace_meta_characters(args.replacement)

            if action == ReplaceAction.Stop:
                break

            if action != ReplaceAction.Skip:
                # WORDSNET-19913 The new option is introduced to recognize substitutions within replacing string.
                if self.is_use_substitutions:
                    replace_with = expand(match, replace_with)

                if self.replace_substring(replace_with, cur_match_index, match.end() - match.start()):
                    replace_count += 1

            remaining_matches -= 1
            i += step

        return replace_count

    def replace_substring(self, replacement: str, offset: int, length: int) -> bool:
        # This is first node which will be deleted during the replacing process.
        start_node = self._FindReplace__indexer.get_node_by_position(offset)

        # We mimic Word and do not replace shapes.
        if start_node.node_type == NodeType.Shape:
            return False

        # Word expands SmartTags if any text within it is replaced.
        if isinstance(start_node.parent_node, SmartTag):
            self.expand_smart_tag_to_para(start_node)

        # The text of the run may be longer than the text we have to replace.
        if start_node.node_type == NodeType.Run:
            self.split_run(offset, start_node)

        # Word applies formatting to the inserted content from the node where the new content will be inserted.
        self.update_ref_formatting(offset)

        text_to_delete = self._FindReplace__indexer.text.substring(offset, length)

        # WORDSNET-26924, 23740 Changed the order of deletion/insertion.
        insert_index = offset + len(text_to_delete)

        # This is last node which will be deleted during the replacing process.
        end_node = None
        # WORDSNET-28047 Check index greater 0 to avoid possible exception.
        if insert_index > 0:
            end_node = self._FindReplace__indexer.get_node_by_position(insert_index - 1)

        # WORDSNET-28047 There can be previously removed nodes after which we are going
        # to insert a new replacement string. Check here Parent instead of IsRemoved.
        if end_node is None or end_node.parent_node is None:
            # This is a node before we insert replacement.
            ref_node = self._FindReplace__indexer.get_node_by_position(insert_index)
            if ref_node is None or ref_node.parent_node is None:
                return False

            if ref_node.node_level == NodeLevel.Inline:
                run = Run(self._FindReplace__doc, replacement, ref_node.run_pr)
                ref_node.insert_previous(run)
                return True

            return False

        # And this should be split the same as first replacing node above.
        if end_node.node_type == NodeType.Run:
            self.split_run(insert_index, end_node)

        # Word expands SmartTags if any text within it is replaced.
        if isinstance(end_node.parent_node, SmartTag):
            self.expand_smart_tag_to_para(end_node)

        # First we insert new text.
        self.split_and_insert(insert_index, replacement)

        # Then delete old text.
        self.split_and_delete(offset, text_to_delete)

        return True

    @property
    def replacing_callback(self) -> IReplacingCallback:
        return self._FindReplace__options.replacing_callback if self._FindReplace__options is not None else None

    @staticmethod
    def sort_pending_list(list: list[Node]) -> None:
        from functools import cmp_to_key as _cmp_to_key
        from aspose.words_foss.model.findreplace.findreplace import FindReplace

        # Headers/footers are only sorted. Let's keep order of other nodes unchanged.
        old_order = []
        old_order.extend(list)
        list.clear()

        header_footers = []
        section = None
        start_index = -1

        for i in range(len(old_order)):
            node = old_order[i]
            if node.node_type == NodeType.HeaderFooter:
                header_footer = node
                if section is not None and header_footer.parent_section is not section:
                    comparer = FindReplace.HeaderFooterComparer(
                        section.page_setup.different_first_page_header_footer
                    )
                    header_footers.sort(key=_cmp_to_key(comparer.compare))
                    list.extend(header_footers)
                    FindReplace.add_nodes(old_order, start_index + 1, i - 1, list, NodeType.HeaderFooter)

                    header_footers.clear()
                    start_index = i
                else:
                    if start_index < 0:
                        start_index = i

                header_footers.append(header_footer)
                section = header_footer.parent_section

            if section is None:
                list.append(node)

        if len(header_footers) > 0:

            comparer = FindReplace.HeaderFooterComparer(
                section.page_setup.different_first_page_header_footer
            )
            header_footers.sort(key=_cmp_to_key(comparer.compare))
            list.extend(header_footers)
            FindReplace.add_nodes(old_order, start_index + 1, len(old_order) - 1, list, NodeType.HeaderFooter)

    def split_and_delete(self, start: int, text: str) -> None:
        chunk = StringBuilder(len(text))

        chunk_start = start

        for ch in text:
            if self.is_special_char(ch):
                if chunk.length > 0:
                    self.delete_text(chunk_start, chunk.length)

                self.delete_special_char(chunk_start + chunk.length, ch)
                chunk_start += chunk.length + 1
                chunk.length = 0
            else:
                chunk.append(ch)

        if chunk.length > 0:
            self.delete_text(chunk_start, chunk.length)

    def split_and_insert(self, pos: int, text: str) -> None:
        # Reference node to insert content after.
        ref_node = self._FindReplace__indexer.get_node_by_position(pos - 1)

        chunk = StringBuilder(len(text))

        for ch in text:
            if self.is_special_char(ch):
                if chunk.length > 0:
                    ref_node = self.insert_text(ref_node, chunk.to_string(), pos)
                    chunk.length = 0

                ref_node = self.insert_special_char(ref_node, ch)
            else:
                chunk.append(ch)

        if chunk.length > 0:
            self.insert_text(ref_node, chunk.to_string(), pos)