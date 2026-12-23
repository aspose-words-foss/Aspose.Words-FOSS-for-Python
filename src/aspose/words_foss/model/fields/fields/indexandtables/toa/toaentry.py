from __future__ import annotations

from abc import ABC, abstractmethod
from typing import overload

from aspose.words_foss.model.text.run import Run
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting.attrboolex import AttrBoolEx
    from aspose.words_foss.model.document.documentbase import DocumentBase
    from dotnet.encoding import StringBuilder
    from aspose.words_foss.model.nodes.navigation.noderange import NodeRange
    from aspose.words_foss.model.nodes.manipulation.nodetextcollector import NodeTextCollector
    from aspose.words_foss.model.text.runpr import RunPr
else:
    AttrBoolEx = _lazy_import(globals(), 'AttrBoolEx', 'aspose.words_foss.model.formatting.attrboolex', 'AttrBoolEx')
    StringBuilder = _lazy_import(globals(), 'StringBuilder', 'dotnet.encoding', 'StringBuilder')
    NodeTextCollector = _lazy_import(globals(), 'NodeTextCollector', 'aspose.words_foss.model.nodes.manipulation.nodetextcollector', 'NodeTextCollector')
    RunPr = _lazy_import(globals(), 'RunPr', 'aspose.words_foss.model.text.runpr', 'RunPr')


class ToaEntry:
    NullSequenceNumber: int = -2147483648

    __bold: RunPr
    __italic: RunPr
    __bold_italic: RunPr

    @classmethod
    def _static_init(cls) -> None:
        cls.__bold = RunPr()
        cls.__bold.bold = AttrBoolEx.True_
        cls.__italic = RunPr()
        cls.__italic.italic = AttrBoolEx.True_
        cls.__bold_italic = RunPr()
        cls.__bold_italic.bold = AttrBoolEx.True_
        cls.__bold_italic.italic = AttrBoolEx.True_

    def __init__(self, range: NodeRange) -> None:
        self.__pages: list[ToaEntry.IPageContainer] = []
        self.__range = range
        self.__range_document: DocumentBase = range.document

    @property
    def range(self) -> NodeRange:
        return self.__range

    def add_page(self, page: ToaEntry.ToaEntryPage, sequenceNumber: int) -> None:
        if sequenceNumber == ToaEntry.NullSequenceNumber:
            self.append(page)
        else:
            self.append(ToaEntry.SequencedPage(sequenceNumber, page))

    @staticmethod
    def add_page_number(builder: ToaEntry.PagesRunsBuilder, sequencedPage: ToaEntry.SequencedPage, sequenceSeparator: str, page: int, isBold: bool, isItalic: bool) -> None:
        text = ToaEntry.build_sequenced_page_number_string(sequencedPage, sequenceSeparator, page)
        builder.add(text, isBold, isItalic)

    def add_page_range(self, isBold: bool, isItalic: bool, start: int, end: int, sequenceNumber: int) -> None:
        self.add_page(ToaEntry.ToaEntryPageRange(isBold, isItalic, start, end), sequenceNumber)

    def add_page_range_error(self, isBold: bool, isItalic: bool, pageNumber: int, sequenceNumber: int) -> None:
        self.add_page(ToaEntry.ToaEntryPageRangeError(isBold, isItalic, pageNumber), sequenceNumber)

    def add_single_page(self, isBold: bool, isItalic: bool, pageNumber: int, sequenceNumber: int) -> None:
        self.add_page(ToaEntry.ToaEntrySinglePage(isBold, isItalic, pageNumber), sequenceNumber)

    def append(self, item: ToaEntry.IPageContainer) -> None:
        count = len(self.__pages)
        last = self.__pages[count - 1] if count != 0 else None
        if last is not None:
            if last == item:
                return
            if self.replace_single_page_with_page_range(last, item):
                return
        self.__pages.append(item)

    @staticmethod
    def are_duplicates(x: ToaEntry.ToaEntryPage, y: ToaEntry.ToaEntryPage) -> bool:
        single_page = x if isinstance(x, ToaEntry.ToaEntrySinglePage) else None
        page_range_error = y if isinstance(y, ToaEntry.ToaEntryPageRangeError) else None
        if single_page is None or page_range_error is None:
            return False
        return single_page.number == page_range_error.number

    @overload
    def build_pages_runs(self, document: DocumentBase, usePassim: bool, pageNumberListSeparator: str, sequenceSeparator: str, pageRangeSeparator: str, /) -> list[Run]: ...
    @overload
    def build_pages_runs(builder: ToaEntry.PagesRunsBuilder, pages: list[ToaEntry.IPageContainer], pageNumberListSeparator: str, pageRangeSeparator: str, sequenceSeparator: str, /) -> None: ...
    def build_pages_runs(self, document: DocumentBase | ToaEntry.PagesRunsBuilder, usePassim: bool | list[ToaEntry.IPageContainer], pageNumberListSeparator: str, sequenceSeparator: str, pageRangeSeparator: str, /) -> list[Run] | None:
        if isinstance(self, ToaEntry):
            if usePassim and self.is_passim():
                return ToaEntry.build_passim(document)
            builder = ToaEntry.PagesRunsBuilder(document)
            ToaEntry.build_pages_runs(builder, self.__pages, False, pageNumberListSeparator, sequenceSeparator, pageRangeSeparator)
            return builder.runs
        builder = self
        pages = document
        for i, container in enumerate(pages):
            sequenced_page = container if isinstance(container, ToaEntry.SequencedPage) else None
            page = container.page
            if i != 0:
                builder.add(pageNumberListSeparator)
            single_page = page if isinstance(page, ToaEntry.ToaEntrySinglePage) else None
            if single_page is not None:
                ToaEntry.add_page_number(builder, sequenced_page, sequenceSeparator, single_page.number, single_page.is_bold, single_page.is_italic)
                continue
            page_range = page if isinstance(page, ToaEntry.ToaEntryPageRange) else None
            if page_range is not None:
                ToaEntry.add_page_number(builder, sequenced_page, sequenceSeparator, page_range.start, page_range.is_start_bold, page_range.is_start_italic)
                builder.add(pageRangeSeparator)
                ToaEntry.add_page_number(builder, sequenced_page, sequenceSeparator, page_range.end, page_range.is_end_bold, page_range.is_end_italic)
                continue
            page_range_error = page if isinstance(page, ToaEntry.ToaEntryPageRangeError) else None
            if page_range_error is not None:
                builder.add("Error! Not a valid bookmark in entry on page ", ToaEntry.__bold)
                ToaEntry.add_page_number(builder, sequenced_page, sequenceSeparator, page_range_error.number, page_range_error.is_bold, page_range_error.is_italic)
                continue
        return None

    @staticmethod
    def build_passim(document: DocumentBase) -> list[Run]:
        result: list[Run] = []
        result.append(Run(document, "passim"))
        return result

    @staticmethod
    def build_sequenced_page_number_string(sequencedPage: ToaEntry.SequencedPage, sequenceSeparator: str, page: int) -> str:
        if sequencedPage is None:
            return str(page)
        return str(sequencedPage.sequence_number) + sequenceSeparator + str(page)

    def copy_from(self, entry: ToaEntry) -> None:
        for page in entry.__pages:
            self.append(page)

    @staticmethod
    def get_formatting(isBold: bool, isItalic: bool) -> RunPr:
        if isBold and isItalic:
            return ToaEntry.__bold_italic
        if isBold:
            return ToaEntry.__bold
        if isItalic:
            return ToaEntry.__italic
        return None

    def is_passim(self) -> bool:
        limit = 5
        if len(self.__pages) < limit:
            return False
        last = self.__pages[0].page
        duplicates = 0
        for i in range(1, len(self.__pages)):
            current = self.__pages[i].page
            if current == last or ToaEntry.are_duplicates(current, last) or ToaEntry.are_duplicates(last, current):
                duplicates += 1
            last = current
        return len(self.__pages) - duplicates >= limit

    def replace_single_page_with_page_range(self, last: ToaEntry.IPageContainer, item: ToaEntry.IPageContainer) -> bool:
        last_page = last.page
        if not isinstance(last_page, ToaEntry.ToaEntrySinglePage):
            return False
        item_page = item.page
        if not isinstance(item_page, ToaEntry.ToaEntryPageRange):
            return False
        if last_page.number != item_page.start:
            return False
        last_seq = last if isinstance(last, ToaEntry.SequencedPage) else None
        item_seq = item if isinstance(item, ToaEntry.SequencedPage) else None
        if last_seq is not None and item_seq is not None and last_seq.sequence_number != item_seq.sequence_number:
            return False
        item_page.is_start_bold = last_page.is_bold
        item_page.is_start_italic = last_page.is_italic
        self.__pages[len(self.__pages) - 1] = item
        return True

    def to_string(self) -> str:
        builder = StringBuilder()
        builder.append(NodeTextCollector.get_text(self.range))
        builder.append(" [")
        builder.append(", ".join(str(page) for page in self.__pages))
        builder.append("]")
        return builder.to_string()

    def __str__(self) -> str:
        return self.to_string()

    class IPageContainer(ABC):
        @property
        @abstractmethod
        def page(self) -> ToaEntry.ToaEntryPage:
            raise NotImplementedError

    class ToaEntryPage(IPageContainer):
        @property
        def page(self) -> ToaEntry.ToaEntryPage:
            return self

    class ToaEntryPageRange(ToaEntryPage):
        def __init__(self, isBold: bool, isItalic: bool, start: int, end: int) -> None:
            self.__is_start_bold = isBold
            self.__is_start_italic = isItalic
            self.__is_end_bold = isBold
            self.__is_end_italic = isItalic
            self.__start = start
            self.__end = end

        @property
        def end(self) -> int:
            return self.__end

        @property
        def is_end_bold(self) -> bool:
            return self.__is_end_bold

        @property
        def is_end_italic(self) -> bool:
            return self.__is_end_italic

        @property
        def is_start_bold(self) -> bool:
            return self.__is_start_bold

        @is_start_bold.setter
        def is_start_bold(self, value: bool) -> None:
            self.__is_start_bold = value

        @property
        def is_start_italic(self) -> bool:
            return self.__is_start_italic

        @is_start_italic.setter
        def is_start_italic(self, value: bool) -> None:
            self.__is_start_italic = value

        @property
        def start(self) -> int:
            return self.__start

        def to_string(self) -> str:
            return str(self.__start) + "-" + str(self.__end)

        def __str__(self) -> str:
            return self.to_string()

    class ToaEntryPageRangeError(ToaEntryPage):
        def __init__(self, isBold: bool, isItalic: bool, number: int) -> None:
            self.__is_bold = isBold
            self.__is_italic = isItalic
            self.__number = number

        @overload
        def equals(self, obj: object, /) -> bool: ...
        @overload
        def equals(self, other: ToaEntry.ToaEntryPageRangeError, /) -> bool: ...
        def equals(self, obj: object | ToaEntry.ToaEntryPageRangeError, /) -> bool:
            if obj is None:
                return False
            if self is obj:
                return True
            if type(obj) is not type(self):
                return False
            return self.__number == obj.__number

        def get_hash_code(self) -> int:
            return self.__number

        @property
        def is_bold(self) -> bool:
            return self.__is_bold

        @property
        def is_italic(self) -> bool:
            return self.__is_italic

        @property
        def number(self) -> int:
            return self.__number

        def to_string(self) -> str:
            return "<Error>" + str(self.__number)

        def __str__(self) -> str:
            return self.to_string()

        def __eq__(self, other: object) -> bool:
            return self.equals(other)

        def __hash__(self) -> int:
            return self.get_hash_code()

    class ToaEntrySinglePage(ToaEntryPage):
        def __init__(self, isBold: bool, isItalic: bool, number: int) -> None:
            self.__is_bold = isBold
            self.__is_italic = isItalic
            self.__number = number

        @overload
        def equals(self, obj: object, /) -> bool: ...
        @overload
        def equals(self, other: ToaEntry.ToaEntrySinglePage, /) -> bool: ...
        def equals(self, obj: object | ToaEntry.ToaEntrySinglePage, /) -> bool:
            if obj is None:
                return False
            if self is obj:
                return True
            if type(obj) is not type(self):
                return False
            return self.__number == obj.__number

        def get_hash_code(self) -> int:
            return self.__number

        @property
        def is_bold(self) -> bool:
            return self.__is_bold

        @property
        def is_italic(self) -> bool:
            return self.__is_italic

        @property
        def number(self) -> int:
            return self.__number

        def to_string(self) -> str:
            return str(self.__number)

        def __str__(self) -> str:
            return self.to_string()

        def __eq__(self, other: object) -> bool:
            return self.equals(other)

        def __hash__(self) -> int:
            return self.get_hash_code()

    class SequencedPage(IPageContainer):
        def __init__(self, sequenceNumber: int, number: ToaEntry.ToaEntryPage) -> None:
            self.__sequence_number = sequenceNumber
            self.__number = number

        @overload
        def equals(self, obj: object, /) -> bool: ...
        @overload
        def equals(self, other: ToaEntry.SequencedPage, /) -> bool: ...
        def equals(self, obj: object | ToaEntry.SequencedPage, /) -> bool:
            if obj is None:
                return False
            if self is obj:
                return True
            if type(obj) is not ToaEntry.SequencedPage:
                return False
            return self.__sequence_number == obj.__sequence_number and self.__number == obj.__number

        def get_hash_code(self) -> int:
            value = ((self.__sequence_number * 397) ^ hash(self.__number)) & 0xFFFFFFFF
            return value - 0x100000000 if value >= 0x80000000 else value

        @property
        def page(self) -> ToaEntry.ToaEntryPage:
            return self.__number

        @property
        def sequence_number(self) -> int:
            return self.__sequence_number

        def to_string(self) -> str:
            return "<" + str(self.__sequence_number) + ">" + str(self.__number)

        def __str__(self) -> str:
            return self.to_string()

        def __eq__(self, other: object) -> bool:
            return self.equals(other)

        def __hash__(self) -> int:
            return self.get_hash_code()

    class PagesRunsBuilder:
        def __init__(self, document: DocumentBase) -> None:
            self.__document: DocumentBase = document
            self.__runs: list[Run] = []

        @overload
        def add(self, text: str, /) -> None: ...
        @overload
        def add(self, text: str, isBold: bool, isItalic: bool, /) -> None: ...
        @overload
        def add(self, text: str, runPr: RunPr, /) -> None: ...
        def add(self, text: str, isBold: bool | RunPr = ..., isItalic: bool = ..., /) -> None:
            if isinstance(isBold, RunPr):
                run_pr = isBold
            elif isBold is ...:
                run_pr = None
            else:
                run_pr = ToaEntry.get_formatting(isBold, isItalic)
            if run_pr is None:
                run_pr = RunPr()
            count = len(self.__runs)
            if count > 0:
                last_run = self.__runs[count - 1]
                if last_run.run_pr.equals(run_pr):
                    last_run.text += text
                    return
            self.__runs.append(Run(self.__document, text, run_pr))

        @property
        def runs(self) -> list[Run]:
            return self.__runs


ToaEntry._static_init()