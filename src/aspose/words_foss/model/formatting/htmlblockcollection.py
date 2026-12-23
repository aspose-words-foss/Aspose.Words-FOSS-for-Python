from __future__ import annotations

from typing import overload

from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.formatting import paraattr
    from aspose.words_foss.model.formatting import tableattr
    from aspose.foundation.collections.generic.sortedintegerlistgeneric import SortedIntegerListGeneric
    from aspose.words_foss.model.formatting.htmlblock import HtmlBlock
    from aspose.words_foss.model.text.parapr import ParaPr
    from aspose.words_foss.model.tables.tablepr import TablePr
else:
    paraattr = _lazy_import(globals(), 'paraattr', 'aspose.words_foss.model.formatting', 'paraattr')
    tableattr = _lazy_import(globals(), 'tableattr', 'aspose.words_foss.model.formatting', 'tableattr')
    SortedIntegerListGeneric = _lazy_import(globals(), 'SortedIntegerListGeneric', 'aspose.foundation.collections.generic.sortedintegerlistgeneric', 'SortedIntegerListGeneric')
    ParaPr = _lazy_import(globals(), 'ParaPr', 'aspose.words_foss.model.text.parapr', 'ParaPr')
    TablePr = _lazy_import(globals(), 'TablePr', 'aspose.words_foss.model.tables.tablepr', 'TablePr')


class HtmlBlockCollection:
    def __init__(self) -> None:
        self.__blocks: SortedIntegerListGeneric[HtmlBlock] = SortedIntegerListGeneric()

    @overload
    def add(self, htmlBlock: HtmlBlock, /) -> None: ...
    @overload
    def add(self, blocks: HtmlBlockCollection, /) -> None: ...
    def add(self, htmlBlock: HtmlBlock | HtmlBlockCollection, /) -> None:
        if isinstance(htmlBlock, HtmlBlockCollection):
            for i in range(htmlBlock.count):
                block = htmlBlock.get_html_block_by_index(i)
                self.add(block)
            return
        # WORDSNET-11139 Ignore items with duplicate ids.
        if self.__blocks[htmlBlock.id] is not None:
            return
        self.__blocks.add(htmlBlock.id, htmlBlock)
        htmlBlock.html_block_collection = self

    def clone(self) -> HtmlBlockCollection:
        lhs = HtmlBlockCollection()
        for i in range(self.__blocks.count):
            lhs.add(self.get_html_block_by_index(i).clone())
        return lhs

    @property
    def count(self) -> int:
        return self.__blocks.count

    @overload
    def expand(self, srcParaPr: ParaPr, dstParaPr: ParaPr, expandParent: bool, /) -> None: ...
    @overload
    def expand(self, dstTablePr: TablePr, htmlBlockId: int, expandParent: bool, /) -> None: ...
    def expand(self, srcParaPr: ParaPr | TablePr, dstParaPr: ParaPr | int, expandParent: bool, /) -> None:
        if isinstance(srcParaPr, TablePr):
            dst_table_pr = srcParaPr
            html_block_id = dstParaPr
            para_pr = ParaPr()
            self.get_expanded_para_pr(html_block_id, expandParent).expand_to(para_pr)
            # Take in attention only margin attributes for a while.
            start_index = paraattr.HtmlMarginLeft
            for i in range(start_index, paraattr.HtmlMarginBottom + 1):
                if para_pr[i] is not None:
                    dst_table_pr[i - start_index + tableattr.HtmlMarginLeft] = para_pr[i]
        else:
            html_block_id = srcParaPr.get_direct_attr(paraattr.HtmlBlockId)
            if html_block_id is not None:
                self.get_expanded_para_pr(html_block_id, expandParent).expand_to(dstParaPr)

    def get_expanded_para_pr(self, htmlBlockId: int, expandParent: bool) -> ParaPr:
        html_block = self.get_html_block_by_id(htmlBlockId)

        if html_block is None:
            return ParaPr()

        if expandParent:
            exp_para_pr = self.get_expanded_para_pr(html_block.parent_id, True)

            # Expand formatting of this block.
            html_block.para_pr.expand_to(exp_para_pr)
            return exp_para_pr
        else:
            return html_block.para_pr

    def get_html_block_by_id(self, id: int) -> HtmlBlock:
        return self.__blocks[id]

    def get_html_block_by_index(self, index: int) -> HtmlBlock:
        return self.__blocks.get_by_index(index)

    def index_of_key(self, id: int) -> int:
        return self.__blocks.index_of_key(id)

    def remove_formatting(self, tablePr: TablePr) -> None:
        # Take in attention only margin attributes for a while.
        for i in range(tableattr.HtmlMarginBottom, tableattr.HtmlMarginLeft - 1, -1):
            if tablePr.contains(i):
                tablePr.remove(i)