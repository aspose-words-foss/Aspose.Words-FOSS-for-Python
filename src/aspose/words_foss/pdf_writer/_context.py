"""Structural protocol for the PDF sub-renderers' ``writer`` parameter.

Lets the sub-renderer modules type their ``writer`` without importing
:class:`LdmPdfWriter` (which would form a runtime circular import).
``LdmPdfWriter`` satisfies it structurally.
"""

from typing import Any, Optional, Protocol, Union

from fpdf import FPDF

from aspose.words_foss import light_document_model as ldm
from aspose.words_foss.foss_saving import PdfSaveOptions


class PDFWriterContext(Protocol):
    options: PdfSaveOptions

    _page_width: float
    _page_height: float
    _page_margin_left: float
    _page_margin_right: float
    _page_margin_bottom: float
    _page_number_offset: int
    # ``page_bands.PageLayout`` of the current page.
    _layout: Any

    _anchor_links: dict[str, int]
    _bookmark_names: Optional[set[str]]
    _pre_rendered_shapes: set[int]
    _space_before_dropped_pf: Optional[ldm.FossParagraphFormat]

    _paragraph_renderer: Any
    _shape_renderer: Any
    _table_renderer: Any

    def _link_target_for(self, pdf: FPDF, url: Optional[str]) -> Union[int, str]: ...

    def break_flow(self, pdf: FPDF) -> None: ...

    def manual_break(self, pdf: FPDF, brk: str) -> None: ...

    def page_number(self, pdf: FPDF) -> int: ...

    def page_count(self, field_name: str) -> Optional[int]: ...

    def _estimate_child_height(
        self, child: Union[ldm.FossParagraph, ldm.FossTable], col_w_mm: float,
        prev: Union[ldm.FossParagraph, ldm.FossTable, None] = None,
    ) -> float: ...

    def _estimate_blocks_height(
        self, children: list[Union[ldm.FossParagraph, ldm.FossTable]], col_w_mm: float
    ) -> float: ...
