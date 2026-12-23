from __future__ import annotations
from aspose.words_foss.model.tables.cell import Cell
from aspose.words_foss.model.nodes.nodetype import NodeType
from aspose.foundation import _fast_paths
from aspose.words_foss import _fast_body
from typing import TYPE_CHECKING
from aspose.foundation._lazy_import import lazy as _lazy_import
if TYPE_CHECKING:
    from aspose.words_foss.model.tables.cellmerge import CellMerge
    from aspose.words_foss.rw.nrx.reader.nrxcellprreaderbase import NrxCellPrReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxdocumentreaderbase import NrxDocumentReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxparaprreaderbase import NrxParaPrReaderBase
    from aspose.words_foss.rw.nrx.reader.nrxstoryreaderbase import NrxStoryReaderBase
else:
    CellMerge = _lazy_import(globals(), 'CellMerge', 'aspose.words_foss.model.tables.cellmerge', 'CellMerge')
    NrxCellPrReaderBase = _lazy_import(globals(), 'NrxCellPrReaderBase', 'aspose.words_foss.rw.nrx.reader.nrxcellprreaderbase', 'NrxCellPrReaderBase')


class NrxCellReaderBase:
    def __init__(self, storyReader: NrxStoryReaderBase, paraPrReader: NrxParaPrReaderBase, cellPrReader: NrxCellPrReaderBase) -> None:
        self.__story_reader: NrxStoryReaderBase = storyReader
        self.__para_pr_reader: NrxParaPrReaderBase = paraPrReader
        self.__cell_pr_reader: NrxCellPrReaderBase = cellPrReader

    @staticmethod
    def is_continue_h_merging_cell(cell: Cell) -> bool:
        if cell.cell_pr.horizontal_merge != CellMerge.Previous:
            return False

        # MS Word treats CellMerge.Previous as None unless there is a preceding CellMerge.First.
        first_cell = cell.previous_cell
        while first_cell is not None and first_cell.cell_pr.horizontal_merge == CellMerge.Previous:
            first_cell = first_cell.previous_cell

        return first_cell is not None and first_cell.cell_pr.horizontal_merge == CellMerge.First

    def read(self, reader: NrxDocumentReaderBase) -> None:
        if _fast_paths.ENABLED:
            if _fast_body.read_cell(self, reader) is not _fast_paths.DECLINED:
                return
        self._read_cell_port(reader)

    def _read_cell_port(self, reader: NrxDocumentReaderBase) -> None:
        cell = Cell(reader.document)
        reader.add_and_push_container(cell)

        xml_reader = reader.xml_reader
        while xml_reader.read_child("tc"):
            local_name = xml_reader.local_name
            if local_name == "tcPr":
                self.__cell_pr_reader.read(reader, cell.cell_pr)
            elif local_name == "pPr":
                self.__para_pr_reader.read(reader, reader.GlobalParaPr, reader.GlobalParagraphBreakRunPr)
            elif local_name == "tcW":
                # WORDSNET-4327 Resiliency. Normally tcW occurs inside tcPr, but we've got one here
                # and MS Word seems to read it okay. So do we now.
                cell.cell_pr.set_preferred_width_and_width(xml_reader.read_length(reader.compliance_info))
            elif local_name == "hMerge":
                # WORDSNET-15721 "Horizontally merged cell" element occurred in unexpected place.
                # Implement resiliency and read "hMerge" element from "tc" level.
                NrxCellPrReaderBase.read_h_merge(xml_reader, cell.cell_pr)
            else:
                # WORDSNET-13301 Text of second and later cells in a merged cell range was included in extracted
                # text, although Fixed Grid Calculator replaces such cells with grid spans. So, do not read
                # children of that cells on fixed table layout (when Table.AllowAutoFit is true).
                if (not reader.is_docx
                        or not reader.load_options.skip_formatting
                        or cell.parent_table.allow_auto_fit
                        or not NrxCellReaderBase.is_continue_h_merging_cell(cell)):
                    self.__story_reader.read_child(reader)

        reader.pop_container(NodeType.Cell)
