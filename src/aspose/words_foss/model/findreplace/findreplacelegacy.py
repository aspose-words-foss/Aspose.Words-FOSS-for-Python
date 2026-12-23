from __future__ import annotations

import re
from typing import TYPE_CHECKING, overload

from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentNullException
    from dotnet.exceptions import InvalidOperationException
    from dotnet.exceptions import NotSupportedException
    from aspose.words_foss.model.nodes.indexing.nodeindexer import NodeIndexer
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
    from aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions import NodeTextCollectorOptions
    from aspose.words_foss.model.nodes.nodeutil import get_depth
    from aspose.words_foss.model.findreplace.replaceaction import ReplaceAction
    from aspose.words_foss.model.findreplace.replacingargs import ReplacingArgs
    from aspose.words_foss.model.markup.sdt.sdtcontenthelper import replace_data_bound_content
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentNullException = _lazy_import(globals(), 'ArgumentNullException', 'dotnet.exceptions', 'ArgumentNullException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    NotSupportedException = _lazy_import(globals(), 'NotSupportedException', 'dotnet.exceptions', 'NotSupportedException')
    NodeIndexer = _lazy_import(globals(), 'NodeIndexer', 'aspose.words_foss.model.nodes.indexing.nodeindexer', 'NodeIndexer')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    NodeTextCollector = _lazy_import(globals(), 'NodeTextCollector', 'aspose.words_foss.model.nodes.manipulation.nodetextcollector', 'NodeTextCollector')
    NodeTextCollectorOptions = _lazy_import(globals(), 'NodeTextCollectorOptions', 'aspose.words_foss.model.nodes.manipulation.nodetextcollectoroptions', 'NodeTextCollectorOptions')
    get_depth = _lazy_import(globals(), 'get_depth', 'aspose.words_foss.model.nodes.nodeutil', 'get_depth')
    ReplaceAction = _lazy_import(globals(), 'ReplaceAction', 'aspose.words_foss.model.findreplace.replaceaction', 'ReplaceAction')
    ReplacingArgs = _lazy_import(globals(), 'ReplacingArgs', 'aspose.words_foss.model.findreplace.replacingargs', 'ReplacingArgs')
    replace_data_bound_content = _lazy_import(globals(), 'replace_data_bound_content', 'aspose.words_foss.model.markup.sdt.sdtcontenthelper', 'replace_data_bound_content')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')

if TYPE_CHECKING:
    from aspose.words_foss.model.nodes.compositenode import CompositeNode
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from aspose.words_foss.model.findreplace.ireplacingcallback import IReplacingCallback
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.text.run import Run


class FindReplaceLegacy:
    __cannot_replace_chars: list[str] = ['\x01', '\x02', '\x03', '\x04', '\x07', '\x0c', '\r', '\x13', '\x14', '\x15']
    __cannot_insert_chars: list[str] = ['\x01', '\x02', '\x03', '\x04', '\x07', '\r', '\x13', '\x14', '\x15']

    class ReplacementInfo:
        def __init__(self) -> None:
            self.__last_run: Run = None
            self.__pos_delta: int = 0

        @property
        def last_run(self) -> Run:
            return self.__last_run

        @last_run.setter
        def last_run(self, value: Run) -> None:
            self.__last_run = value

        @property
        def pos_delta(self) -> int:
            return self.__pos_delta

        @pos_delta.setter
        def pos_delta(self, value: int) -> None:
            self.__pos_delta = value

    @overload
    def __init__(self, rootNode: Node, pattern: re.Pattern[str], replacement: str, handler: IReplacingCallback, isForward: bool, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, pattern: re.Pattern[str], replacement: str, handler: IReplacingCallback, isForward: bool, /) -> None: ...
    @overload
    def __init__(self, rootNode: Node, oldValue: str, newValue: str, isMatchCase: bool, isMatchWholeWord: bool, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, oldValue: str, newValue: str, isMatchCase: bool, isMatchWholeWord: bool, /) -> None: ...
    def __init__(self, rootNode: Node | NodeRange, pattern: re.Pattern[str] | str, replacement: str, handler: IReplacingCallback | bool, isForward: bool, /) -> None:
        self.__root_node: Node = None
        self.__node_range: NodeRange = None
        self.__doc: DocumentBase = None
        self.__pattern: re.Pattern[str] = None
        self.__replacement: str = None
        self.__replacing_callback: IReplacingCallback = None
        self.__is_forward: bool = False

        if isinstance(pattern, str):
            # The text overloads: this(rootNode, TextToPattern(oldValue, isMatchCase, isMatchWholeWord), newValue, null, false).
            pattern = FindReplaceLegacy.text_to_pattern(pattern, handler, isForward)
            handler = None
            isForward = False

        if isinstance(rootNode, NodeRange):
            self.__node_range = rootNode
        else:
            self.root_node = rootNode
        self.pattern = pattern
        self.replacement = replacement
        self.replacing_callback = handler
        self.is_forward = isForward
        self.__doc = rootNode.document

    @property
    def root_node(self) -> Node:
        return self.__root_node

    @root_node.setter
    def root_node(self, value: Node) -> None:
        if value is None:
            raise ArgumentNullException("value")
        self.__root_node = value

    @property
    def pattern(self) -> re.Pattern[str]:
        return self.__pattern

    @pattern.setter
    def pattern(self, value: re.Pattern[str]) -> None:
        if value is None:
            raise ArgumentNullException("value")

        if value.pattern == "":
            raise ArgumentException("The search string cannot be empty.")

        # No pointing checking for break characters in the regex because the pattern
        # can capture them even if they are not specified explicitly.

        self.__pattern = value

    @property
    def replacement(self) -> str:
        return self.__replacement

    @replacement.setter
    def replacement(self, value: str) -> None:
        if value is None:
            raise ArgumentNullException("value")

        if any(c in FindReplaceLegacy.__cannot_insert_chars for c in value):
            raise ArgumentException("The replace string cannot contain special or break characters.")

        self.__replacement = value

    @property
    def replacing_callback(self) -> IReplacingCallback:
        return self.__replacing_callback

    @replacing_callback.setter
    def replacing_callback(self, value: IReplacingCallback) -> None:
        self.__replacing_callback = value

    @property
    def is_forward(self) -> bool:
        return self.__is_forward

    @is_forward.setter
    def is_forward(self, value: bool) -> None:
        self.__is_forward = value

    def do_replacing_callback(self, args: ReplacingArgs, nodeIndexer: NodeIndexer) -> ReplaceAction:
        tree_change_count = self.__doc.tree_change_count

        action = self.__replacing_callback.replacing(args)

        if self.__doc.tree_change_count != tree_change_count:
            if not self.__is_forward:
                # WORDSNET-9902 Should rebuild indexes after document tree was changed.
                nodeIndexer.update()
            else:
                # Further replacements are disabled because wrong result may be got.
                raise InvalidOperationException(
                    "Cannot perform further replacements since the document has been changed.")

        return action

    def get_common_parent(self, node1: Node, node2: Node) -> CompositeNode:
        node_depth1 = get_depth(node1)
        node_depth2 = get_depth(node2)

        parent1 = node1.parent_node if node_depth2 > node_depth1 else node2.parent_node

        while parent1 is not None:
            parent2 = node2.parent_node if node_depth2 > node_depth1 else node1.parent_node

            while parent2 is not None:
                if parent1 is parent2:
                    return parent1

                parent2 = parent2.parent_node

            parent1 = parent1.parent_node

        return self.__doc

    def get_matches(self) -> list[re.Match]:
        if self.__node_range is not None:
            options = NodeTextCollectorOptions()
            options.skip_comment_text = False
            options.skip_footnote_text = False

            return list(self.__pattern.finditer(NodeTextCollector.get_text(self.__node_range, options)))

        return list(self.__pattern.finditer(self.__root_node.get_text()))

    def get_node_indexer(self) -> NodeIndexer:
        if self.__node_range is None:
            return NodeIndexer(self.__root_node)
        return NodeIndexer(self.__node_range)

    def get_parent_node(self) -> Node:
        if self.__node_range is None:
            return self.root_node
        return self.get_common_parent(self.__node_range.start.node, self.__node_range.end.node)

    def replace(self) -> int:
        matches = self.get_matches()

        node_indexer = self.get_node_indexer()
        node_indexer.update()

        replace_count = 0

        # This loop works both for forward and backward replace.
        remaining_matches_count = len(matches)
        step = 1 if self.__is_forward else -1                 # Step of the loop, different depending on direction.
        i = 0 if self.__is_forward else len(matches) - 1      # Initialize the current match index depending on direction.
        last_replacement_info = None                          # Information about the last replacement
        run_pos_delta = 0                                     # Total position delta in the last run, in which
                                                              # replacement was. (For several replacements in one run.)
        while remaining_matches_count > 0:
            match = matches[i]
            match_length = match.end() - match.start()

            # I'm not sure why, but some patterns yield matches of zero length.
            # I don't think I need to try to replace them.
            if match_length > 0:
                # Local position of the match in the first run.
                match_node_start = node_indexer.get_node_start_by_position(match.start())
                match_offset = match.start() - match_node_start
                match_node = node_indexer.get_node_by_position(match.start())
                if (self.__is_forward and
                        last_replacement_info is not None and
                        last_replacement_info.last_run is match_node):
                    # The previous replacement was in the same run: the offset should be corrected.
                    run_pos_delta += last_replacement_info.pos_delta
                    match_offset += run_pos_delta
                else:
                    run_pos_delta = 0

                # WORDSNET-28070 Added a new replacing arg to get match end node.
                end_index = match_offset + match_length
                match_end_node = node_indexer.get_node_by_position(end_index)

                args = ReplacingArgs(match, match_offset, match_node, match_end_node, self.__replacement)
                if self.__replacing_callback is not None:
                    action = self.do_replacing_callback(args, node_indexer)
                else:
                    action = ReplaceAction.Replace

                if action == ReplaceAction.Replace:
                    last_replacement_info = self.replace_occurrence(args)

                    if last_replacement_info.last_run is not None:
                        replace_count += 1
                elif action == ReplaceAction.Skip:
                    pass
                elif action == ReplaceAction.Stop:
                    return replace_count
                else:
                    raise InvalidOperationException("Unknown replace action.")

            i += step
            remaining_matches_count -= 1

        return replace_count

    def replace_occurrence(self, args: ReplacingArgs) -> FindReplaceLegacy.ReplacementInfo:
        info_to_return = FindReplaceLegacy.ReplacementInfo()

        # FindReplace tracking is quite complex task so postpone it till later and
        # suspend tracking during this operation.
        with SuspendTrackRevisionsDocument(self.__doc):
            # Java regex does not support group names, it supports only group indexes.
            if args.group_name is not None:
                group_value = args.match_.groupdict().get(args.group_name)
            else:
                group_index = args.group_index
                group_value = args.match_.group(group_index) if 0 <= group_index <= args.match_.re.groups else None

            # A group that did not take part in the match is empty, as in .NET.
            if group_value is None:
                group_value = ""

            if any(c in FindReplaceLegacy.__cannot_replace_chars for c in group_value):
                raise NotSupportedException("The match includes one or more special or break characters and cannot be replaced.")

            # We shall ignore SpecialChar node.
            if args.match_node.node_type == NodeType.SpecialChar:
                return info_to_return

            first_run = args.match_node

            # We shall replace CustomXML property content to avoid a false positive replacement of SDT content
            # which will be rolled back by a subsequent UpdateDataBoundContent().
            if first_run.parent_node.node_type == NodeType.StructuredDocumentTag:
                sdt = first_run.parent_node
                if not replace_data_bound_content(sdt, self.__pattern, self.__replacement):
                    return info_to_return

            # Keep a counter how much is still to delete.
            remaining_match_length = len(group_value)
            # Where the remove starts in the current run.
            remove_start_in_cur_run = args.match_offset
            cur_run = first_run

            # Loop because the match can span more than one node.
            while remaining_match_length > 0:
                available_to_remove_in_cur_run = cur_run.get_text_length() - remove_start_in_cur_run
                remove_count_in_cur_run = min(available_to_remove_in_cur_run, remaining_match_length)

                text = cur_run.text
                cur_run.text = text[:remove_start_in_cur_run] + text[remove_start_in_cur_run + remove_count_in_cur_run:]

                remaining_match_length -= remove_count_in_cur_run
                remove_start_in_cur_run = 0

                info_to_return.last_run = cur_run
                info_to_return.pos_delta = -remove_count_in_cur_run

                # Select the next node because we might need to remove the current run.
                next_node = cur_run
                while True:
                    # We could get runs, bookmarks, smart tags etc here. Skip all except runs.
                    next_node = next_node.next_pre_order(self.get_parent_node())
                    if next_node is None or next_node.node_type == NodeType.Run:
                        break

                # We normally delete the run node if it becomes empty, but
                # keep the first run for now since it might have to stay to keep the formatting.
                if cur_run is not first_run and cur_run.text == "":
                    cur_run.remove()

                cur_run = next_node

            # Insert new text.
            first_run.text = first_run.text[:args.match_offset] + args.replacement + first_run.text[args.match_offset:]
            # Remove the empty first run if it was completely cleared.
            if first_run.text == "":
                first_run.remove()

            if info_to_return.last_run is first_run:
                # The replacement is in one run.
                info_to_return.pos_delta = len(args.replacement) - len(group_value)

        return info_to_return

    @staticmethod
    def text_to_pattern(oldValue: str, isMatchCase: bool, isMatchWholeWord: bool) -> re.Pattern[str]:
        pattern = re.escape(oldValue)
        if isMatchWholeWord:
            pattern = "\\b" + pattern + "\\b"    # This means extract at the word boundary.

        options = 0 if isMatchCase else re.IGNORECASE

        return re.compile(pattern, options)