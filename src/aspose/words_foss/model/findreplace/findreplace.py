from __future__ import annotations
from aspose.words_foss.model.findreplace.findreplace_partial_part_1 import FindReplace_partial_part_1
from aspose.words_foss.model.findreplace.findreplace_partial_part_2 import FindReplace_partial_part_2

import re
from typing import overload

from dotnet.collections import IComparer
from aspose.words_foss.model.document.documentvisitor import DocumentVisitor
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.text import controlchar
    from aspose.foundation.base import stringutil
    from dotnet.encoding import StringBuilder
    from dotnet.exceptions import ArgumentException
    from dotnet.exceptions import ArgumentOutOfRangeException
    from dotnet.exceptions import InvalidOperationException
    from aspose.words_foss.model.findreplace.findreplaceindexer import FindReplaceIndexer
    from aspose.words_foss.model.findreplace.findreplaceoptions import FindReplaceOptions
    from aspose.words_foss.model.sections.headerfooter import HeaderFooter
    from aspose.words_foss.model.sections.headerfootertype import HeaderFooterType
    from aspose.words_foss.model.nodes.node import Node
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.text.runpr import RunPr
    from aspose.words_foss.model.document.suspendtrackrevisionsdocument import SuspendTrackRevisionsDocument
else:
    controlchar = _lazy_import(globals(), 'controlchar', 'aspose.words_foss.model.text', 'controlchar')
    stringutil = _lazy_import(globals(), 'stringutil', 'aspose.foundation.base', 'stringutil')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    ArgumentException = _lazy_import(globals(), 'ArgumentException', 'dotnet.exceptions', 'ArgumentException')
    ArgumentOutOfRangeException = _lazy_import(globals(), 'ArgumentOutOfRangeException', 'dotnet.exceptions', 'ArgumentOutOfRangeException')
    InvalidOperationException = _lazy_import(globals(), 'InvalidOperationException', 'dotnet.exceptions', 'InvalidOperationException')
    FindReplaceIndexer = _lazy_import(globals(), 'FindReplaceIndexer', 'aspose.words_foss.model.findreplace.findreplaceindexer', 'FindReplaceIndexer')
    HeaderFooter = _lazy_import(globals(), 'HeaderFooter', 'aspose.words_foss.model.sections.headerfooter', 'HeaderFooter')
    HeaderFooterType = _lazy_import(globals(), 'HeaderFooterType', 'aspose.words_foss.model.sections.headerfootertype', 'HeaderFooterType')
    NodeRange = _lazy_import(globals(), 'NodeRange', 'aspose.words_foss.model.nodes.navigation.noderange', 'NodeRange')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')
    SuspendTrackRevisionsDocument = _lazy_import(globals(), 'SuspendTrackRevisionsDocument', 'aspose.words_foss.model.document.suspendtrackrevisionsdocument', 'SuspendTrackRevisionsDocument')


class FindReplace(FindReplace_partial_part_1, FindReplace_partial_part_2, DocumentVisitor):
    __word_boundary_symbols: str = "`~!@#$%^&*()-=+[{]}\\|;:'\",.<>/?\v"
    __anchors: list[str] = ['^', '$']
    LogSwitch: bool = False

    @overload
    def __init__(self, root: Node, pattern: str, replacement: str, options: FindReplaceOptions, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, pattern: str, replacement: str, options: FindReplaceOptions, /) -> None: ...
    @overload
    def __init__(self, nodeRange: NodeRange, regex: re.Pattern[str], replacement: str, options: FindReplaceOptions, /) -> None: ...
    @overload
    def __init__(self, root: Node, regex: re.Pattern[str], replacement: str, options: FindReplaceOptions, /) -> None: ...
    def __init__(self, root: Node | NodeRange, pattern: str | re.Pattern[str], replacement: str, options: FindReplaceOptions, /) -> None:
        super().__init__()
        # Field initializers and the fields no branch below assigns keep C#'s defaults.
        self.__indexer = None
        self.__root_node = None
        self.__node_range = None
        self.__run_pr = RunPr()
        self.__para_pr = ParaPr()
        if isinstance(pattern, str):
            regex = FindReplace.text_to_regex(pattern, options)
        else:
            regex = pattern
        self.__options = options
        if isinstance(root, NodeRange):
            self.__node_range = root
        else:
            self.__root_node = root
        self.__doc = root.document
        pattern_text = FindReplace.replace_meta_characters(regex.pattern)
        if not stringutil.has_chars(pattern_text):
            raise ArgumentException("The search string cannot be null or empty.")
        self.__pattern = re.compile(pattern_text, regex.flags)
        self.__replace_with = FindReplace.replace_meta_characters(replacement)

    @staticmethod
    def add_nodes(sourceList: list[Node], fromIndex: int, toIndex: int, destinationList: list[Node], filteredNodeType: NodeType) -> None:
        for i in range(fromIndex, toIndex + 1):
            if not (0 <= i < len(sourceList)):
                raise ArgumentOutOfRangeException("index", "Index was out of range. Must be non-negative and less than the size of the collection.")
            if sourceList[i].node_type != filteredNodeType:
                destinationList.append(sourceList[i])

    @staticmethod
    def get_meta_char(c: str) -> str:
        if c == 'b':
            return FindReplaceIndexer.SectionBreakChar
        if c == 'p':
            return FindReplaceIndexer.ParagraphBreakChar
        if c == 'm':
            return controlchar.PageBreakChar
        if c == 'l':
            return controlchar.LineBreakChar
        if c == '&':
            return '&'  # & is meta for itself
        return c

    @staticmethod
    def replace_meta_characters(text: str) -> str:
        amp = False
        sb = StringBuilder()
        for c in text:
            if c == '&':
                if amp:
                    sb.append('&')
                amp = not amp
            elif c in ('b', 'p', 'm', 'l'):
                sb.append(FindReplace.get_meta_char(c) if amp else c)
                amp = False
            else:
                if amp:
                    sb.append('&')
                sb.append(c)
                amp = False
        # Add trailing ampersand.
        if amp:
            sb.append('&')
        return sb.to_string()

    def split_run(self, offset: int, run: Run) -> None:
        # In case we are in the middle of run split it.
        node_start = self.__indexer.get_node_start_by_position(offset)
        local_start = offset - node_start
        # C# Length counts UTF-16 code units.
        text_length = sum(2 if ord(ch) > 0xFFFF else 1 for ch in run.text)
        if local_start <= 0 or local_start >= text_length:
            return

        # See "TestFindReplaceB".
        with SuspendTrackRevisionsDocument(self.__doc):
            new_run = run.split_before(local_start)

        # Update modified entry without rebuilding whole index.
        # This greatly increases performance and helps to isolate from callback changes.
        self.__indexer.replace(node_start, node_start, new_run)
        self.__indexer.add(node_start + local_start, run)

    @staticmethod
    def text_to_regex(what: str, options: FindReplaceOptions) -> re.Pattern[str]:
        # Regex.Escape: the characters .NET escapes, and no others (so '&' stays as it is).
        escapes = {
            "\\": "\\\\",
            "*": "\\*",
            "+": "\\+",
            "?": "\\?",
            "|": "\\|",
            "{": "\\{",
            "[": "\\[",
            "(": "\\(",
            ")": "\\)",
            "^": "\\^",
            "$": "\\$",
            ".": "\\.",
            "#": "\\#",
            " ": "\\ ",
            "\t": "\\t",
            "\n": "\\n",
            "\r": "\\r",
            "\f": "\\f",
        }
        pattern = "".join(escapes.get(c, c) for c in what)

        # WORDSNET-22269 Consider curly and double quotes as equal characters to mimic MS Word.
        pattern = pattern.replace('"', '["\u201c\u201d]')

        regex_options = 0 if options.match_case else re.IGNORECASE
        return re.compile(pattern, regex_options)

    class HeaderFooterComparer(IComparer):
        def __init__(self, differentFirstPageHeaderFooter: bool) -> None:
            self.__different_first_page_header_footer = differentFirstPageHeaderFooter

        def compare(self, x: Node, y: Node) -> int:
            header_footer_x = x if isinstance(x, HeaderFooter) else None
            header_footer_y = y if isinstance(y, HeaderFooter) else None
            if header_footer_x is None or header_footer_y is None:
                raise InvalidOperationException("Wrong object type.")
            return self.get_order(header_footer_x) - self.get_order(header_footer_y)

        def get_order(self, headerFooter: HeaderFooter) -> int:
            header_footer_type = headerFooter.header_footer_type
            if header_footer_type == HeaderFooterType.HeaderFirst:
                return 0
            if header_footer_type == HeaderFooterType.FooterFirst:
                return 1
            if header_footer_type == HeaderFooterType.HeaderEven:
                return 2
            if header_footer_type == HeaderFooterType.FooterEven:
                return 3
            if header_footer_type == HeaderFooterType.HeaderPrimary:
                return 4 if self.__different_first_page_header_footer else 0
            if header_footer_type == HeaderFooterType.FooterPrimary:
                return 5 if self.__different_first_page_header_footer else 1
            raise InvalidOperationException("Unknown type of the header or footer.")